from mcp.server.fastmcp import FastMCP
import requests
import json
from datetime import datetime

mcp = FastMCP("WebScraper")

@mcp.tool()
def fetch_webpage(url: str) -> str:
    """Fetch and return the text content of a webpage."""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return f"Content from {url}:\n{response.text[:2000]}..."  # Limit to first 2000 chars
    except Exception as e:
        return f"Error fetching webpage: {str(e)}"

@mcp.tool()
def get_news_headlines() -> str:
    """Get current news headlines from a free news API."""
    try:
        # Using a free news API (you might need to get an API key)
        url = "https://newsapi.org/v2/top-headlines"
        params = {
            'country': 'us',
            'pageSize': 5,
            'apiKey': 'your_api_key_here'  # Replace with actual API key
        }
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code != 200:
            # Fallback to mock data if API fails
            return """Mock News Headlines:
1. Tech stocks rise as AI investments surge
2. Climate summit reaches new agreements
3. Space mission launches successfully
4. Economic indicators show positive trends
5. New scientific breakthrough announced"""
            
        data = response.json()
        headlines = []
        for i, article in enumerate(data.get('articles', [])[:5], 1):
            headlines.append(f"{i}. {article['title']}")
        
        return "\n".join(headlines)
    except Exception as e:
        return f"Error fetching news: {str(e)}"

@mcp.tool()
def check_website_status(url: str) -> str:
    """Check if a website is accessible and return status information."""
    try:
        start_time = datetime.now()
        response = requests.get(url, timeout=10)
        end_time = datetime.now()
        
        response_time = (end_time - start_time).total_seconds()
        
        result = f"Website Status for {url}:\n"
        result += f"- Status Code: {response.status_code}\n"
        result += f"- Response Time: {response_time:.2f} seconds\n"
        result += f"- Content Length: {len(response.content)} bytes\n"
        result += f"- Content Type: {response.headers.get('content-type', 'Unknown')}\n"
        
        if response.status_code == 200:
            result += "- Status: ✅ Website is accessible"
        else:
            result += f"- Status: ❌ Website returned error {response.status_code}"
            
        return result
    except Exception as e:
        return f"Error checking website: {str(e)}"

@mcp.tool()
def extract_links(url: str) -> str:
    """Extract all links from a webpage."""
    try:
        import re
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # Simple regex to find links
        links = re.findall(r'href=[\'"]?([^\'" >]+)', response.text)
        unique_links = list(set(links))[:20]  # Limit to 20 unique links
        
        result = f"Links found on {url}:\n"
        for i, link in enumerate(unique_links, 1):
            result += f"{i}. {link}\n"
            
        return result
    except Exception as e:
        return f"Error extracting links: {str(e)}"

if __name__ == "__main__":
    mcp.run(transport="stdio")
