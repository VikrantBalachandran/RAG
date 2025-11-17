"""
Configuration file for API keys and settings.
Uses environment variables for security.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings:
    """
    Application settings and configuration.
    All API keys are loaded from environment variables.
    """
    
    # API Keys - Load from environment variables
    # Try Streamlit secrets first, then fall back to .env
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
    
    # For Streamlit Cloud - also check streamlit secrets
    try:
        import streamlit as st
        if hasattr(st, 'secrets'):
            GROQ_API_KEY = st.secrets.get("GROQ_API_KEY", GROQ_API_KEY)
    except:
        pass
    
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    
    # Web Search Configuration
    WEB_SEARCH_ENGINE = "duckduckgo"  # No API key needed
    
    # Vector Database Configuration
    VECTOR_DB_DIR = "vector_store"
    EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
    
    # LLM Configuration
    DEFAULT_TEMPERATURE = 0.2
    DEFAULT_MODEL = "groq"
    DEFAULT_GROQ_MODEL = "llama-3.3-70b-versatile"  # Updated active model
    
    # RAG Configuration
    CHUNK_SIZE = 400
    CHUNK_OVERLAP = 50
    DEFAULT_K_RESULTS = 3
    
    @classmethod
    def validate(cls):
        """Validate that required API keys are set."""
        if not cls.GROQ_API_KEY:
            raise ValueError(
                "GROQ_API_KEY not found in environment variables. "
                "Please create a .env file with your API key."
            )
        return True

# Create settings instance
settings = Settings()

# Validate on import (optional - comment out if you want to handle validation elsewhere)
try:
    settings.validate()
except ValueError as e:
    print(f"⚠️  Configuration Warning: {e}")
    print("The application may not work correctly without proper API keys.")