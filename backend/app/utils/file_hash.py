import hashlib

def calculate_file_hash(file_content: bytes) -> str:
    """Generate unique hash for document content to detect duplicates."""
    return hashlib.md5(file_content).hexdigest()