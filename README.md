🔬 Real-Time Scientific Discovery Summarizer

An intelligent chatbot that combines RAG (Retrieval-Augmented Generation) with live web search to provide accurate, up-to-date scientific information.


🎯 Overview
This chatbot helps scientists, researchers, and students access scientific information through:

📚 RAG Vector Database - Curated scientific knowledge base with 100+ indexed documents
🌐 Live Web Search - Real-time information from DuckDuckGo when needed
🤖 Smart Automatic Switching - Intelligently chooses the best source based on query type
📝 Dual Response Modes - Concise summaries or detailed explanations

Key Innovation: Time-Sensitive Detection
The system automatically detects when queries need current information (keywords like "today", "latest", "recent") and uses web search instead of the static RAG database.

✨ Features
Mandatory Features (NeoStats Requirements)
✅ RAG Integration - FAISS vector store with HuggingFace embeddings
✅ Live Web Search - DuckDuckGo integration with automatic fallback
✅ Response Modes - Concise (2-3 sentences) vs Detailed (comprehensive)
Additional Features (Going Beyond)
⭐ Smart Automatic Fallback - Intelligent source selection
⭐ Time-Sensitive Detection - Keyword-based query analysis
⭐ Multi-Page Navigation - Chat and Instructions pages
⭐ Source Attribution - Transparent about information sources
⭐ Chat History - Persistent conversation during session
⭐ Context Viewer - See actual source documents
⭐ Error Handling - Graceful fallbacks with helpful messages

🚀 Quick Start
Prerequisites
Python 3.8 or higher
Groq API key (free at console.groq.com)
Installation

bash
   pip install -r requirements.txt
Set up API key
bash
   # Copy the example file
   cp .env.example .env
   
   # Edit .env and add your Groq API key
   GROQ_API_KEY=your_actual_api_key_here
Build the vector store (first time only)
bash
   python setup_vectorstore.py
This downloads scientific articles and creates the FAISS index (~2 minutes).

Test the setup (optional but recommended)
bash
   python test_setup.py
Run the application
bash
   streamlit run app.py

📖 Usage
Example Queries
For RAG (uses local knowledge base):

"What is quantum computing?"
"Explain photosynthesis in detail"
"How does DNA replication work?"
"What is CRISPR technology?"
For Web Search (uses live internet search):

"Latest AI news today"
"What scientific discoveries happened this week?"
"Recent breakthroughs in quantum physics"
"Current research on climate change"
Response Modes
Concise Mode: Short, 2-3 sentence summaries - perfect for quick facts
Detailed Mode: Comprehensive explanations with context and examples
Navigation
Chat Page: Main chatbot interface
Instructions Page: Complete setup guide and usage tips


Backend:

LangChain - AI orchestration framework
Groq - Fast LLM inference (Llama 3.3 70B)
FAISS - Vector similarity search
HuggingFace - Sentence transformers (all-MiniLM-L6-v2)
DuckDuckGo - Web search (no API key needed!)
Frontend:

Streamlit - Interactive web UI
Python 3.8+ - Core language
🧪 Testing
Run the test suite to verify everything is working:

bash
python test_setup.py
Expected Output:

✅ PASS - Imports
✅ PASS - Configuration
✅ PASS - Embedding Model
✅ PASS - LLM
✅ PASS - Web Search
✅ PASS - Vector Store

🎉 ALL TESTS PASSED!
Manual Testing
Try these queries in the app:

RAG Test: "What is quantum computing?"
Should show: Source: 📘 RAG Vector Database
Web Search Test: "Latest AI news today"
Should show: Source: 🌐 Web Search (time-sensitive query)
Mode Toggle: Ask same question in both modes
Concise: Short answer
Detailed: Long answer
🐛 Troubleshooting
Issue: "Error loading resources"
Solution: Run the vector store setup first:

bash
python setup_vectorstore.py
Issue: "Invalid API key" or "Model decommissioned"
Solution: Check your .env file:

env
GROQ_API_KEY=gsk_your_actual_key_here
Make sure you're using the correct model (llama-3.3-70b-versatile).

Issue: Web search not working
Possible causes:

Internet connection issues
DuckDuckGo rate limiting
Package version mismatch

Solutions:
bash
# Update the package
pip install ddgs --upgrade

# Test manually
python -c "from utils.web_search import duckduckgo_search; print(duckduckgo_search('test'))"
Issue: Slow first load
This is normal! The first time you run the app:

Embedding model downloads (~100MB) - happens once
Vector store loads (~1-2 seconds)
Subsequent loads are instant due to caching
Issue: "Running load_resources()" message
This is expected! Streamlit is caching resources for faster performance. The message appears briefly during:

First page load
Model initialization
Vector store loading
After initial load, everything is cached and fast.

📊 Performance
Response Time: < 3 seconds average
Embedding Model: 384 dimensions
Vector Database: 100+ scientific documents
Context Window: Up to 32K tokens
Supported Queries: Unlimited (web search fallback)


📝 Documentation
Additional Guides
QUICKSTART.md - Step-by-step setup guide
GROQ_MODELS.md - Available Groq models reference
COMPLETE_PROJECT_STRUCTURE.md - Detailed file descriptions
API Documentation
Groq Console: https://console.groq.com/docs
LangChain Docs: https://python.langchain.com
Streamlit Docs: https://docs.streamlit.io
FAISS Guide: https://github.com/facebookresearch/faiss



🙏 Acknowledgments
NeoStats - For the challenge and opportunity
Groq - For fast LLM inference
LangChain - For the AI orchestration framework
Streamlit - For the amazing web framework
HuggingFace - For embedding models
Facebook AI Research - For FAISS

📧 Contact
Vikrant B
Email: vikrantbalachandran@gmail.com
LinkedIn: linkedin.com/in/vikrantbalachandran

]
🎯 Project Status
✅ All mandatory features implemented
✅ Additional features added
✅ Fully tested and working
✅ Deployed and accessible
✅ Documentation complete
✅ Ready for evaluation



🔄 Version History
v1.0 (November 2025) - Initial release for NeoStats Challenge
RAG integration with FAISS
Live web search with DuckDuckGo
Smart automatic fallback
Multi-page navigation
Response modes (Concise/Detailed)
Thank you for checking out this project! 🚀

