"""
Real-Time Scientific Discovery Summarizer
An intelligent chatbot combining RAG and live web search
"""

import streamlit as st
from models.llm import get_chatgroq_model
from models.embeddings import get_embedding_model
from utils.web_search import duckduckgo_search
from utils.chains import build_chain
from utils.response_models import concise_prompt, detailed_prompt

# Page config
st.set_page_config(
    page_title="Scientific Discovery Summarizer",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

def is_time_sensitive_query(query: str) -> bool:
    """
    Check if query is asking for current/recent information.
    Returns True if query needs web search for fresh data.
    """
    time_sensitive_keywords = [
        'today', 'latest', 'recent', 'current', 'now', 
        'this week', 'this month', 'this year', '2025', '2024',
        'yesterday', 'breaking', 'news', 'happening',
        'just', 'new', 'upcoming', 'tomorrow'
    ]
    
    query_lower = query.lower()
    return any(keyword in query_lower for keyword in time_sensitive_keywords)

def should_use_web_search(query: str, docs: list) -> bool:
    """
    Determine if web search should be used instead of RAG.
    
    Args:
        query: User's query
        docs: Retrieved documents from RAG
    
    Returns:
        True if web search should be used, False if RAG is sufficient
    """
    # Check 1: Time-sensitive queries always use web search
    if is_time_sensitive_query(query):
        return True
    
    # Check 2: No documents found
    if not docs or len(docs) == 0:
        return True
    
    # Check 3: Documents seem irrelevant (very short or generic)
    avg_length = sum(len(doc.page_content) for doc in docs) / len(docs)
    if avg_length < 50:  # Less than 50 characters average
        return True
    
    return False

def instructions_page():
    """Instructions and setup page"""
    st.title("🔬 Scientific Discovery Summarizer")
    st.markdown("### Instructions & Setup Guide")
    
    st.markdown("""
    ## Welcome! 👋
    
    This intelligent chatbot helps you access scientific information through:
    - 📚 **RAG (Retrieval-Augmented Generation)** - Curated scientific knowledge base
    - 🌐 **Live Web Search** - Real-time information from the internet
    - 🤖 **Smart Automatic Switching** - Intelligently chooses the best source
    
    ---
    
    ## 🔧 Installation
    
    Install the required dependencies:
    
    ```bash
    pip install -r requirements.txt
    ```
    
    ---
    
    ## 🔑 API Key Setup
    
    ### Groq API Key (Required)
    
    1. Visit [Groq Console](https://console.groq.com/keys)
    2. Sign up or log in
    3. Create a new API key
    4. Create a `.env` file in the project root:
    
    ```env
    GROQ_API_KEY=your_actual_api_key_here
    ```
    
    
    ---
    
    ## 📊 Features
    
    ### 1. RAG Integration
    - Vector embeddings with FAISS
    - 100+ scientific documents indexed
    - Fast semantic search
    
    ### 2. Live Web Search
    - DuckDuckGo integration (no API key needed!)
    - Automatic fallback when RAG lacks information
    - Real-time scientific news and discoveries
    
    ### 3. Response Modes
    - **Concise**: Short, 2-3 sentence summaries
    - **Detailed**: Comprehensive explanations
    
    ### 4. Smart Automatic Switching
    - Detects time-sensitive queries ("today", "latest", etc.)
    - Uses RAG for established scientific knowledge
    - Uses web search for current information
    
    ---
    
    ## 🎯 How to Use
    
    1. **Go to the Chat page** (use navigation in sidebar)
    2. **Choose response mode** (Concise or Detailed)
    3. **Ask any scientific question!**
    
    ### Example Queries:
    
    **For RAG (local knowledge base):**
    - "What is quantum computing?"
    - "Explain photosynthesis"
    - "How does DNA replication work?"
    
    **For Web Search (current information):**
    - "Latest AI news today"
    - "Recent scientific discoveries"
    - "What happened in science this week?"
    
    ---
    
    ## 💡 Tips
    
    - The system automatically chooses the best source
    - View context to see where information came from
    - Use Concise mode for quick answers
    - Use Detailed mode for in-depth explanations
    - Chat history persists during your session
    
    ---
    
    ## 🐛 Troubleshooting
    
    **Issue:** "Error loading resources"
    - Solution: Run `python setup_vectorstore.py` first
    
    **Issue:** "Invalid API key"
    - Solution: Check your `.env` file has correct Groq API key
    
    **Issue:** Web search not working
    - Solution: Check internet connection, DuckDuckGo may be rate limiting
    
    **Issue:** Slow responses
    - Solution: First run downloads embedding model (1-2 minutes)
    
    ---
    
    ## 📚 Documentation
    
    For detailed setup and troubleshooting:
    - Check `README.md` in the project root
    - Review code comments for technical details
    
    ---
    
    **Ready to start? Navigate to the Chat page using the sidebar!** 🚀
    """)

def chat_page():
    """Main chat interface page"""
    st.title("🔬 Real-Time Scientific Discovery Summarizer")
    st.markdown("Ask questions about scientific topics and get answers powered by RAG and live web search!")
    
    # Initialize session state for chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Response mode selection
        mode = st.radio(
            "Response Mode",
            ["Concise", "Detailed"],
            help="Choose between short summaries or detailed explanations"
        )
        
        # Number of RAG results
        k_results = st.slider(
            "Number of RAG Documents",
            min_value=1,
            max_value=5,
            value=3,
            help="Number of documents to retrieve from vector store"
        )
        
        st.divider()
        st.markdown("### About")
        st.info(
            "This chatbot uses RAG (Retrieval-Augmented Generation) "
            "with automatic web search fallback when information is not available "
            "in the local knowledge base."
        )
    
    # Load models and vector store
    @st.cache_resource
    def load_resources():
        """Load LLM, embeddings, and vector store."""
        try:
            from built_vectorstore import vector_store
            
            model = get_chatgroq_model()
            embeddings = get_embedding_model()
            retriever = vector_store.as_retriever(search_kwargs={"k": k_results})
            
            return model, embeddings, retriever, vector_store
        except Exception as e:
            st.error(f"Error loading resources: {e}")
            st.info("💡 Make sure you've run `python setup_vectorstore.py` first!")
            return None, None, None, None
    
    model, embeddings, retriever, vector_store = load_resources()
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if "context" in message and message["role"] == "assistant":
                with st.expander("📚 View Context"):
                    st.text(message["context"][:1000] + "..." if len(message["context"]) > 1000 else message["context"])
    
    # Chat input
    if model is None:
        st.warning("⚠️ Resources not loaded. Please check the Instructions page for setup help.")
        return
    
    query = st.chat_input("Ask about any scientific topic…")
    
    if query:
        # Add user message to chat
        st.session_state.messages.append({"role": "user", "content": query})
        
        with st.chat_message("user"):
            st.markdown(query)
        
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            context_placeholder = st.container()
            
            try:
                context = ""
                context_source = ""
                
                # AUTOMATIC SEARCH LOGIC: Try RAG first, fallback to web search if needed
                try:
                    # Step 1: Try RAG first
                    docs = retriever.invoke(query)
                    
                    # Step 2: Intelligently decide whether to use RAG or web search
                    if should_use_web_search(query, docs):
                        # Use web search
                        context = duckduckgo_search(query)
                        
                        # Determine specific reason
                        if is_time_sensitive_query(query):
                            context_source = "🌐 Web Search (time-sensitive query)"
                        elif not docs or len(docs) == 0:
                            context_source = "🌐 Web Search (no RAG results found)"
                        else:
                            context_source = "🌐 Web Search (RAG results not relevant)"
                    else:
                        # Use RAG results
                        context = "\n\n".join([doc.page_content for doc in docs])
                        context_source = "📘 RAG Vector Database"
                        
                except Exception as e:
                    # RAG error - automatically fallback to web search
                    st.warning(f"RAG retrieval failed: {e}. Automatically switching to web search...")
                    context = duckduckgo_search(query)
                    context_source = "🌐 Web Search (RAG error fallback)"
                
                # Check if context is empty
                if not context or context.strip() == "":
                    context = "No relevant information found. Please try rephrasing your question."
                    context_source = "❌ No results"
                
                # Display context source
                with context_placeholder:
                    st.info(f"**Source:** {context_source}")
                
                # Select prompt template based on mode
                if mode == "Concise":
                    final_prompt = concise_prompt(context, query)
                else:
                    final_prompt = detailed_prompt(context, query)
                
                # Build chain and get response
                chain = build_chain(model)
                
                # Invoke the chain with the formatted prompt
                with st.spinner("Generating response..."):
                    response = chain.invoke(final_prompt)
                
                # Extract response text
                if hasattr(response, "content"):
                    response_text = response.content
                elif isinstance(response, str):
                    response_text = response
                else:
                    response_text = str(response)
                
                # Display response
                response_placeholder.markdown(response_text)
                
                # Add assistant message to chat history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response_text,
                    "context": context,
                    "source": context_source
                })
                
                # Show context in expander
                with st.expander("📚 View Retrieved Context"):
                    st.text(context[:2000] + "..." if len(context) > 2000 else context)
            
            except Exception as e:
                error_msg = f"❌ Error: {str(e)}"
                response_placeholder.error(error_msg)
                st.exception(e)  # Show full traceback for debugging
                
                # Add error to chat history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_msg
                })

def main():
    """Main application entry point"""
    
    # Navigation
    with st.sidebar:
        st.title("📚 Navigation")
        page = st.radio(
            "Go to:",
            ["Chat", "Instructions"],
            index=0
        )
        
        # Add clear chat button in sidebar for chat page
        if page == "Chat":
            st.divider()
            if st.button("🗑️ Clear Chat History", use_container_width=True):
                st.session_state.messages = []
                st.rerun()
    
    # Route to appropriate page
    if page == "Instructions":
        instructions_page()
    elif page == "Chat":
        chat_page()
    
    # Footer
    if page == "Chat":
        st.divider()
        st.markdown(
            """
            <div style='text-align: center; color: gray;'>
            Developed using Streamlit and LangChain, Powered by Groq 🚀
            </div>
            """,
            unsafe_allow_html=True
        )

if __name__ == "__main__":
    main()