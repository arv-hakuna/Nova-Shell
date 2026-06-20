import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    API_KEY = os.getenv("OPENAI_API_KEY")
    MODEL = "gpt-4o-mini"
    # Directories the AI is NOT allowed to touch (Safety)
    RESTRICTED_PATHS = ["C:/Windows", "/etc", "/bin", "/sbin", "/usr/bin"]
    
    @classmethod
    def validate(cls):
        if not cls.API_KEY:
            raise ValueError("OPENAI_API_KEY not found in environment. Please create a .env file.")
