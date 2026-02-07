import os
from dotenv import load_dotenv

# Load .env from backend directory so the key is found regardless of CWD
_BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
load_dotenv(dotenv_path=os.path.join(_BACKEND_DIR, ".env"))

class Settings:
    PROJECT_NAME: str = "RAG Company Chatbot"
    VERSION: str = "1.0.0"
    
    # API Keys (strip whitespace and optional quotes so .env doesn't break the key)
    _raw_key: str = (os.getenv("GOOGLE_API_KEY") or "").strip()
    GOOGLE_API_KEY: str = _raw_key.strip('"').strip("'") if _raw_key else ""
    #GROQ_API_KEY: str = os.getenv("GROQ_API_KEY")
    
    # Paths
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    DATA_DIR = os.path.join(BASE_DIR, "data")
    RAW_DIR = os.path.join(DATA_DIR, "raw")
    PROCESSED_DIR = os.path.join(DATA_DIR, "processed")
    VECTOR_DB_PATH = os.path.join(BASE_DIR, "vector_store", "chroma")
    
    # RAG Settings
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"
    LLM_MODEL: str = "gemini-pro" # or "mixtral-8x7b-32768" for Groq

settings = Settings()

# Ensure directories exist
os.makedirs(settings.RAW_DIR, exist_ok=True)
os.makedirs(settings.PROCESSED_DIR, exist_ok=True)
os.makedirs(settings.VECTOR_DB_PATH, exist_ok=True)