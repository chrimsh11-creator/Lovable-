import requests
from googlesearch import search

def download_to_repo(source_url: str, target_path: str):
    """Download a file from a URL and save it to the repository."""
    try:
        response = requests.get(source_url, stream=True)
        response.raise_for_status()
        with open(target_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        return f"File downloaded from {source_url} to {target_path}"
    except requests.exceptions.RequestException as e:
        return f"Error downloading file from {source_url}: {e}"

def fetch_website(url: str, formats: str = 'markdown'):
    """Fetches a website and temporarily saves its content."""
    try:
        response = requests.get(url)
        response.raise_for_status()
        # In a real implementation, we would convert to the specified formats.
        # For now, we'll just return the text content.
        return response.text
    except requests.exceptions.RequestException as e:
        return f"Error fetching website from {url}: {e}"

def web_search(query: str, num_results: int = 5, imageLinks: int = 0, links: int = 0, category: str = None):
    """Performs a web search and returns relevant results with text content."""
    try:
        # The googlesearch library doesn't support all the parameters,
        # so we will ignore imageLinks, links, and category for now.
        search_results = search(query, num_results=num_results)
        return "\n".join(search_results)
    except Exception as e:
        return f"An error occurred during web search: {e}"
