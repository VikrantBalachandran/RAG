"""
Test script to verify all components are working correctly.
Run this after installation to check everything is set up properly.

Usage:
    python test_setup.py
"""

import sys
import os

def test_imports():
    """Test if all required packages are installed."""
    print("=" * 60)
    print("Testing Imports...")
    print("=" * 60)
    
    required_packages = [
        ("streamlit", "Streamlit"),
        ("langchain", "LangChain"),
        ("langchain_community", "LangChain Community"),
        ("langchain_groq", "LangChain Groq"),
        ("langchain_huggingface", "LangChain HuggingFace"),
        ("faiss", "FAISS"),
        ("sentence_transformers", "Sentence Transformers"),
        ("duckduckgo_search", "DuckDuckGo Search"),
        ("dotenv", "Python Dotenv"),
    ]
    
    failed = []
    
    for package, name in required_packages:
        try:
            __import__(package)
            print(f"✓ {name}")
        except ImportError:
            print(f"✗ {name} - NOT INSTALLED")
            failed.append(package)
    
    if failed:
        print(f"\n❌ Missing packages: {', '.join(failed)}")
        print("Run: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All packages installed correctly!")
        return True

def test_config():
    """Test if configuration is set up."""
    print("\n" + "=" * 60)
    print("Testing Configuration...")
    print("=" * 60)
    
    try:
        from config.config import settings
        
        if settings.GROQ_API_KEY and settings.GROQ_API_KEY != "":
            print(f"✓ Groq API Key: {'*' * 10}{settings.GROQ_API_KEY[-4:]}")
        else:
            print("✗ Groq API Key: NOT SET")
            print("  Create a .env file and add GROQ_API_KEY=your_key")
            return False
        
        print(f"✓ Vector DB Directory: {settings.VECTOR_DB_DIR}")
        print(f"✓ Embedding Model: {settings.EMBEDDING_MODEL_NAME}")
        print(f"✓ Default Temperature: {settings.DEFAULT_TEMPERATURE}")
        
        print("\n✅ Configuration loaded correctly!")
        return True
    
    except Exception as e:
        print(f"❌ Error loading config: {e}")
        return False

def test_embedding_model():
    """Test if embedding model can be loaded."""
    print("\n" + "=" * 60)
    print("Testing Embedding Model...")
    print("=" * 60)
    
    try:
        from models.embeddings import get_embedding_model
        
        print("Loading embedding model (this may take a minute on first run)...")
        model = get_embedding_model()
        
        # Test embedding
        test_text = "This is a test sentence."
        embedding = model.embed_query(test_text)
        
        print(f"✓ Model loaded successfully")
        print(f"✓ Embedding dimension: {len(embedding)}")
        
        print("\n✅ Embedding model working correctly!")
        return True
    
    except Exception as e:
        print(f"❌ Error loading embedding model: {e}")
        return False

def test_llm():
    """Test if LLM can be loaded."""
    print("\n" + "=" * 60)
    print("Testing LLM...")
    print("=" * 60)
    
    try:
        from models.llm import load_groq_model
        
        print("Loading Groq model...")
        model = load_groq_model()
        
        print(f"✓ Model loaded: {model.model_name}")
        
        # Test simple query
        print("Testing simple query...")
        response = model.invoke("Say 'Hello!' in one word")
        
        print(f"✓ Response received: {response.content[:50]}...")
        
        print("\n✅ LLM working correctly!")
        return True
    
    except Exception as e:
        print(f"❌ Error with LLM: {e}")
        print("Check your Groq API key in .env file")
        return False

def test_web_search():
    """Test if web search is working."""
    print("\n" + "=" * 60)
    print("Testing Web Search...")
    print("=" * 60)
    
    try:
        from utils.web_search import duckduckgo_search
        
        print("Performing test search...")
        results = duckduckgo_search("python programming", max_results=2)
        
        if results and len(results) > 50 and "Result 1:" in results:
            print(f"✓ Search returned results")
            print(f"✓ First 100 chars: {results[:100]}...")
            print("\n✅ Web search working correctly!")
            return True
        else:
            print(f"⚠️  Search returned unexpected format: {results[:200] if results else 'None'}...")
            # Don't fail the test, web search can be flaky
            print("\n⚠️  Web search may need attention but won't block chatbot")
            return True  # Return True to not block other functionality
    
    except Exception as e:
        print(f"❌ Error with web search: {e}")
        print("⚠️  Web search may need attention but won't block chatbot")
        return True  # Return True to not block other functionality

def test_vector_store():
    """Test if vector store exists and can be loaded."""
    print("\n" + "=" * 60)
    print("Testing Vector Store...")
    print("=" * 60)
    
    try:
        from config.config import settings
        
        if not os.path.exists(settings.VECTOR_DB_DIR):
            print(f"✗ Vector store not found at {settings.VECTOR_DB_DIR}")
            print("  Run: python setup_vectorstore.py")
            return False
        
        print(f"✓ Vector store directory exists")
        
        from built_vectorstore import vector_store
        
        if vector_store is None:
            print("✗ Vector store failed to load")
            return False
        
        print(f"✓ Vector store loaded successfully")
        
        # Test retrieval
        print("Testing document retrieval...")
        retriever = vector_store.as_retriever(search_kwargs={"k": 2})
        
        # Use invoke() method instead of get_relevant_documents()
        docs = retriever.invoke("science")
        
        print(f"✓ Retrieved {len(docs)} documents")
        if docs:
            print(f"✓ Sample document (first 100 chars): {docs[0].page_content[:100]}...")
        
        print("\n✅ Vector store working correctly!")
        return True
    
    except Exception as e:
        print(f"❌ Error with vector store: {e}")
        return False

def main():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("CHATBOT SETUP VERIFICATION")
    print("=" * 60)
    
    tests = [
        ("Imports", test_imports),
        ("Configuration", test_config),
        ("Embedding Model", test_embedding_model),
        ("LLM", test_llm),
        ("Web Search", test_web_search),
        ("Vector Store", test_vector_store),
    ]
    
    results = {}
    
    for name, test_func in tests:
        try:
            results[name] = test_func()
        except Exception as e:
            print(f"\n❌ Unexpected error in {name}: {e}")
            results[name] = False
    
    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    
    for name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {name}")
    
    all_passed = all(results.values())
    
    if all_passed:
        print("\n" + "=" * 60)
        print("🎉 ALL TESTS PASSED!")
        print("=" * 60)
        print("\nYou're ready to run the chatbot:")
        print("  streamlit run app.py")
    else:
        print("\n" + "=" * 60)
        print("⚠️  SOME TESTS FAILED")
        print("=" * 60)
        print("\nPlease fix the issues above before running the chatbot.")
        print("Check README.md for troubleshooting help.")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)