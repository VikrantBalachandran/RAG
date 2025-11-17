import os
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from models.embeddings import get_embedding_model
from config.config import settings

def load_and_split(urls=None):
    """
    Load and split documents from URLs.
    
    Args:
        urls: List of URLs to load. If None, uses default scientific URLs.
        
    Returns:
        list: Split documents ready for embedding
    """
    try:
        if urls is None:
            urls = [
                "https://www.nature.com",
                "https://www.sciencedaily.com/news/top/science/"
            ]
        
        loader = WebBaseLoader(urls)
        docs = loader.load()
        
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=400, 
            chunk_overlap=50
        )
        
        split_docs = splitter.split_documents(docs)
        print(f"Successfully loaded and split {len(split_docs)} document chunks")
        return split_docs
    
    except Exception as e:
        print(f"Error loading documents: {e}")
        return []

def build_vector_store(documents):
    """
    Build FAISS vector store from documents.
    
    Args:
        documents: List of documents to embed
        
    Returns:
        FAISS: Vector store with embedded documents
    """
    try:
        if not documents:
            raise ValueError("No documents provided to build vector store")
        
        embeddings = get_embedding_model()
        vector_store = FAISS.from_documents(documents, embeddings)
        
        print(f"Successfully built vector store with {len(documents)} documents")
        return vector_store
    
    except Exception as e:
        print(f"Error building vector store: {e}")
        raise

def save_vector_store(vector_store, path=None):
    """
    Save vector store to disk.
    
    Args:
        vector_store: FAISS vector store to save
        path: Directory path to save to (uses settings.VECTOR_DB_DIR if None)
    """
    try:
        if path is None:
            path = settings.VECTOR_DB_DIR
        
        os.makedirs(path, exist_ok=True)
        vector_store.save_local(path)
        print(f"Vector store saved to {path}")
    
    except Exception as e:
        print(f"Error saving vector store: {e}")
        raise

def retrieve_context(query, vector_db, k=3):
    """
    Retrieve relevant documents from vector store.
    
    Args:
        query: Search query
        vector_db: FAISS vector store
        k: Number of documents to retrieve
        
    Returns:
        list: Retrieved documents
    """
    try:
        results = vector_db.similarity_search(query, k=k)
        return results
    
    except Exception as e:
        print(f"Error retrieving context: {e}")
        return []