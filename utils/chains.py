from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

def build_chain(llm, retriever=None):
    """
    Build a simple chain that passes input directly to LLM.
    If retriever is provided, it can be used for RAG context.
    """
    # Simple chain: input -> LLM -> output
    chain = (
        RunnablePassthrough()
        | llm
        | StrOutputParser()
    )
    
    return chain

def format_docs(docs):
    """Helper function to format retrieved documents."""
    return "\n\n".join(doc.page_content for doc in docs)