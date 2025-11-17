"""
Load the pre-built vector store.
Run setup_vectorstore.py first if vector_store/ doesn't exist.
"""

import os
from langchain_community.vectorstores import FAISS
from models.embeddings import get_embedding_model
from config.config import settings

def load_vector_store():
    """
    Load the FAISS vector store from disk.
    
    Returns:
        FAISS: Loaded vector store
    """
    try:
        # Check if vector store exists
        if not os.path.exists(settings.VECTOR_DB_DIR):
            raise FileNotFoundError(
                f"Vector store not found at {settings.VECTOR_DB_DIR}. "
                "Please run 'python setup_vectorstore.py' first."
            )
        
        # Load embeddings model
        embeddings = get_embedding_model()
        
        # Load vector store
        vector_store = FAISS.load_local(
            settings.VECTOR_DB_DIR,
            embeddings,
            allow_dangerous_deserialization=True
        )
        
        print(f"✓ Vector store loaded successfully from {settings.VECTOR_DB_DIR}")
        return vector_store
    
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        print("\nTo fix this:")
        print("1. Run: python setup_vectorstore.py")
        print("2. Wait for vector store to be built")
        print("3. Run: streamlit run app.py")
        raise
    
    except Exception as e:
        print(f"❌ Error loading vector store: {e}")
        raise

# Load vector store when module is imported
try:
    vector_store = load_vector_store()
except Exception as e:
    print(f"\n⚠️  Warning: Failed to load vector store")
    print(f"Error: {e}")
    print("\nThe app may not work correctly without a vector store.")
    print("Please run 'python setup_vectorstore.py' to create it.\n")
    vector_store = None