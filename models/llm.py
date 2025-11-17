"""
LLM Model Configuration
Supports multiple providers: Groq, OpenAI, Google Gemini
"""

import os
from langchain_groq import ChatGroq
from config.config import settings

def get_chatgroq_model():
    """
    Initialize and return the Groq chat model.
    
    Returns:
        ChatGroq: Configured Groq chat model instance
        
    Raises:
        RuntimeError: If model initialization fails
    """
    try:
        # Initialize the Groq chat model with the API key from config
        groq_model = ChatGroq(
            api_key=settings.GROQ_API_KEY,
            model="llama-3.3-70b-versatile",  # Fast and capable model
            temperature=settings.DEFAULT_TEMPERATURE,
        )
        return groq_model
    except Exception as e:
        raise RuntimeError(f"Failed to initialize Groq model: {str(e)}")

def load_groq_model(tools=None):
    """
    Load Groq model (legacy function for compatibility).
    
    Args:
        tools: Optional tools for the model
        
    Returns:
        ChatGroq: Configured Groq chat model
    """
    try:
        model = ChatGroq(
            model="llama-3.3-70b-versatile",
            api_key=settings.GROQ_API_KEY,
            temperature=settings.DEFAULT_TEMPERATURE,
        )
        return model
    except Exception as e:
        raise RuntimeError(f"Failed to load Groq model: {str(e)}")