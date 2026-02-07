import google.generativeai as genai
from app.core.config import settings

# Configure the API key
genai.configure(api_key=settings.GOOGLE_API_KEY)

# ⚠️ UPDATED: Using the new model found in your list
model = genai.GenerativeModel('gemini-2.5-flash')

def generate_answer(prompt: str):
    """Calls Gemini API."""
    try:
        # Standard generation call
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error communicating with LLM: {str(e)}"