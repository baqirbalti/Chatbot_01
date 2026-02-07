import re

def clean_text(text: str) -> str:
    """Normalize text and remove excessive whitespace/noise."""
    # Remove special characters but keep basic punctuation
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    return text