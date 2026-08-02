# src/llm.py

from langchain_google_genai import ChatGoogleGenerativeAI
from config import settings

def get_llm_instance(temperature: float = 0.2) -> ChatGoogleGenerativeAI:
    """
    Initializes and returns a LangChain ChatGoogleGenerativeAI LLM instance.
    
    Args:
        temperature: Controls randomness in LLM output. Low (0.2) for factual QA.
        
    Returns:
        ChatGoogleGenerativeAI: Configured LangChain chat model wrapper.
    """
    if not settings.GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY is missing in environment settings!")

    llm = ChatGoogleGenerativeAI(
        google_api_key=settings.GEMINI_API_KEY,
        model=settings.DEFAULT_MODEL,
        temperature=temperature
    )
    
    return llm