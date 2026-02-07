from app.core.config import settings

def chunk_text(text: str, filename: str):
    """Splits long text into chunks with overlap."""
    chunks = []
    chunk_size = settings.CHUNK_SIZE
    overlap = settings.CHUNK_OVERLAP
    
    start = 0
    text_len = len(text)
    
    while start < text_len:
        end = start + chunk_size
        chunk = text[start:end]
        
        chunks.append({
            "text": chunk,
            "metadata": {"source": filename}
        })
        
        start += (chunk_size - overlap)
        
    return chunks