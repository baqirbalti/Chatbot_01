from app.ingestion.indexer import collection
from app.ingestion.embedder import get_embedding

def get_relevant_context(query: str, k: int = 3):
    """Embeds query and retrieves top-k chunks from vector store."""
    query_vector = get_embedding(query)
    
    results = collection.query(
        query_embeddings=[query_vector],
        n_results=k
    )
    
    # Format results
    context_text = ""
    sources = []
    
    if results['documents']:
        for i, doc in enumerate(results['documents'][0]):
            meta = results['metadatas'][0][i]
            context_text += f"Source: {meta['source']}\nContent: {doc}\n\n"
            sources.append({"source": meta['source']})
            
    return context_text, sources