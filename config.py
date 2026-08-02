# config.py

import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

class Settings:
    LLAMA_PARSE_API_KEY: str = os.getenv("LLAMA_PARSE_API_KEY", "")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    
    # Defaults
    DEFAULT_MODEL: str = "gemini-2.5-flash-lite"

settings = Settings()