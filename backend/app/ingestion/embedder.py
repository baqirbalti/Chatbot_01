from sentence_transformers import SentenceTransformer
from app.core.config import settings

# Load model once
model = SentenceTransformer(settings.EMBEDDING_MODEL)

def get_embedding(text: str):
    """Converts text into vector."""
    return model.encode(text).tolist()