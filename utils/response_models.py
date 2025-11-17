def concise_prompt(context, query):
    """
    Generate a concise response prompt.
    
    Args:
        context: Retrieved or searched context
        query: User's question
        
    Returns:
        str: Formatted prompt for concise response
    """
    return (
        f"Based on the following context, provide a short and concise answer to the question.\n"
        f"Keep your response brief and to the point (2-3 sentences maximum).\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {query}\n\n"
        f"Concise Answer:"
    )

def detailed_prompt(context, query):
    """
    Generate a detailed response prompt.
    
    Args:
        context: Retrieved or searched context
        query: User's question
        
    Returns:
        str: Formatted prompt for detailed response
    """
    return (
        f"Based on the following context, provide a comprehensive and detailed answer to the question.\n"
        f"Include relevant scientific explanations, examples, and supporting details.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {query}\n\n"
        f"Detailed Answer:"
    )