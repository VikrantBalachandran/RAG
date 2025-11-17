"""
Web search functionality using DuckDuckGo.
Supports both old (duckduckgo-search) and new (ddgs) package names.
"""

# Try importing from new package first, fallback to old package
try:
    from ddgs import DDGS
    PACKAGE_VERSION = "new"
except ImportError:
    try:
        from duckduckgo_search import DDGS
        PACKAGE_VERSION = "old"
    except ImportError:
        print("❌ DuckDuckGo package not installed!")
        print("Install with: pip install ddgs")
        DDGS = None
        PACKAGE_VERSION = "none"

def duckduckgo_search(query: str, max_results: int = 5):
    """
    Perform DuckDuckGo search and return formatted text results.
    
    Args:
        query: Search query string
        max_results: Maximum number of results to return
        
    Returns:
        str: Formatted search results as text
    """
    if DDGS is None:
        return "DuckDuckGo search not available. Please install: pip install ddgs"
    
    try:
        # Create DDGS instance (works for both versions)
        ddgs = DDGS()
        
        # Get search results
        results = list(ddgs.text(query, max_results=max_results))
        
        if not results:
            return "No search results found."
        
        # Format results as readable text
        formatted_results = []
        for i, result in enumerate(results, 1):
            title = result.get('title', 'No title')
            body = result.get('body', 'No description')
            href = result.get('href', '')
            
            formatted_results.append(
                f"Result {i}:\n"
                f"Title: {title}\n"
                f"Description: {body}\n"
                f"URL: {href}\n"
            )
        
        return "\n".join(formatted_results)
    
    except Exception as e:
        error_msg = f"Error performing web search: {str(e)}"
        print(error_msg)
        return error_msg

# Test function
if __name__ == "__main__":
    print(f"Using DuckDuckGo package version: {PACKAGE_VERSION}")
    print("\nTesting search...")
    result = duckduckgo_search("python programming", max_results=2)
    print(result[:500] if len(result) > 500 else result)