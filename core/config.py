import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    # Updated to use GROQ_API_KEY
    API_KEY = os.getenv("GROQ_API_KEY")
    # Llama 3.1 8B Instant is a great fast model for this
    MODEL = "llama-3.1-8b-instant"
    # Directories the AI is NOT allowed to touch (Safety)
    RESTRICTED_PATHS = ["C:/Windows", "/etc", "/bin", "/sbin", "/usr/bin"]
    
    @classmethod
    def validate(cls):
        if not cls.API_KEY:
            raise ValueError("GROQ_API_KEY not found in environment. Please create a .env file.")
