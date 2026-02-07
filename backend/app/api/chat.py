from fastapi import APIRouter, HTTPException
from app.schemas.chat import ChatRequest, ChatResponse
from app.retrieval.retriever import get_relevant_context
from app.core.prompt import RAG_PROMPT_TEMPLATE, NO_CONTEXT_FALLBACK, SYSTEM_PROMPT
from app.llm.gemini import generate_answer # Switch to groq if needed

router = APIRouter()

@router.post("/", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    query = request.message
    
    # 1. Retrieve Context
    context, sources = get_relevant_context(query)
    
    if not context:
        return ChatResponse(answer=NO_CONTEXT_FALLBACK, sources=[])
    
    # 2. Build Prompt
    full_prompt = f"{SYSTEM_PROMPT}\n\n{RAG_PROMPT_TEMPLATE.format(context=context, question=query)}"
    
    # 3. Call LLM
    answer = generate_answer(full_prompt)
    
    return ChatResponse(answer=answer, sources=sources)