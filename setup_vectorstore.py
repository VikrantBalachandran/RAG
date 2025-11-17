"""
Script to build and save the vector store.
Run this once before starting the Streamlit app.

Usage:
    python setup_vectorstore.py
"""

from utils.rag import load_and_split, build_vector_store, save_vector_store
from config.config import settings

def main():
    print("Starting vector store setup...")
    
    # 1. Load and split documents
    print("\n1. Loading and splitting documents from web...")
    documents = load_and_split()
    
    if not documents:
        print("❌ No documents loaded. Please check your internet connection and URLs.")
        return
    
    print(f"✓ Loaded {len(documents)} document chunks")
    
    # 2. Build vector store
    print("\n2. Building vector store with embeddings...")
    try:
        vector_store = build_vector_store(documents)
        print("✓ Vector store built successfully")
    except Exception as e:
        print(f"❌ Error building vector store: {e}")
        return
    
    # 3. Save vector store
    print(f"\n3. Saving vector store to {settings.VECTOR_DB_DIR}...")
    try:
        save_vector_store(vector_store)
        print(f"✓ Vector store saved to {settings.VECTOR_DB_DIR}")
    except Exception as e:
        print(f"❌ Error saving vector store: {e}")
        return
    
    print("\n✅ Setup complete! You can now run the Streamlit app with:")
    print("   streamlit run app.py")

if __name__ == "__main__":
    main()