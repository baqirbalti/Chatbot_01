import chromadb
from app.core.config import settings

# Initialize persistent client
chroma_client = chromadb.PersistentClient(path=settings.VECTOR_DB_PATH)
collection = chroma_client.get_or_create_collection(name="company_docs")

def index_chunks(chunks):
    """Stores embeddings and metadata in ChromaDB."""
    from app.ingestion.embedder import get_embedding
    
    ids = []
    embeddings = []
    metadatas = []
    documents = []
    
    for idx, chunk in enumerate(chunks):
        text = chunk["text"]
        meta = chunk["metadata"]
        
        # Generate ID: filename_chunkIndex
        doc_id = f"{meta['source']}_{idx}"
        
        ids.append(doc_id)
        embeddings.append(get_embedding(text))
        metadatas.append(meta)
        documents.append(text)
    
    if ids:
        collection.add(
            ids=ids,
            embeddings=embeddings,
            metadatas=metadatas,
            documents=documents
        )

def delete_document_from_index(filename: str):
    """Removes all chunks associated with a filename."""
    collection.delete(where={"source": filename})
    
def list_indexed_documents():
    """List unique sources in the DB."""
    # Chroma doesn't have a direct 'select distinct' equivalent easily, 
    # but we can query metadata. 
    # For simplicity in this demo, we might rely on listing raw files in disk 
    # or maintain a separate registry. 
    # Here we perform a dummy peek to ensure connection works.
    return collection.count()