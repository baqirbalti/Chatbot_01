import os
import shutil
from fastapi import UploadFile
from app.core.config import settings
from app.utils.file_hash import calculate_file_hash
from app.utils.text_cleaner import clean_text
from app.ingestion import loader, chunker, indexer

async def process_upload(file: UploadFile):
    """Orchestrates: Save -> Load -> Clean -> Chunk -> Embed -> Index"""
    
    # 1. Save raw file
    file_path = os.path.join(settings.RAW_DIR, file.filename)
    
    content = await file.read()
    with open(file_path, "wb") as f:
        f.write(content)
        
    # 2. Load text
    raw_text = loader.load_file(file_path)
    
    # 3. Clean text
    cleaned_text = clean_text(raw_text)
    
    # 4. Chunk
    chunks = chunker.chunk_text(cleaned_text, file.filename)
    
    # 5. Embed & Index (Handled inside indexer)
    indexer.index_chunks(chunks)
    
    return {"filename": file.filename, "chunks": len(chunks)}

def delete_document(filename: str):
    # Remove from vector store
    indexer.delete_document_from_index(filename)
    
    # Remove from disk
    file_path = os.path.join(settings.RAW_DIR, filename)
    if os.path.exists(file_path):
        os.remove(file_path)
    return True