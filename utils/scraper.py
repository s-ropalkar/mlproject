"""Web scraping utilities for Green Truth Auditor"""

import requests
from bs4 import BeautifulSoup
from typing import Optional


def fetch_title(url: str) -> str:
    response = requests.get(url)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    return soup.title.string if soup.title else ""


def extract_text_from_url(url: str, timeout: int = 5) -> Optional[str]:
    """
    Extract text content from a URL using BeautifulSoup.
    
    Process:
    1. Validate URL format
    2. Fetch page with timeout handling
    3. Extract text from <p> tags
    4. Handle errors gracefully
    5. Return clean combined text
    
    Args:
        url: Target URL to scrape
        timeout: Request timeout in seconds (default: 5)
        
    Returns:
        Combined text from all <p> tags, or None if error occurs
    """
    try:
        # Validate URL format
        if not url or not isinstance(url, str):
            print("❌ Error: Invalid URL format")
            return None
        
        if not url.startswith(("http://", "https://")):
            url = "https://" + url  # Add https if missing
        
        # Fetch webpage with timeout
        print(f"🔍 Fetching content from: {url}")
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()  # Raise exception for bad status codes
        
        # Parse HTML content
        soup = BeautifulSoup(response.text, "html.parser")
        
        # Extract all paragraph text
        paragraphs = soup.find_all("p")
        
        if not paragraphs:
            print("⚠️  Warning: No <p> tags found on page")
            return ""
        
        # Combine text from all paragraphs
        text_list = [p.get_text().strip() for p in paragraphs]
        combined_text = " ".join(text_list)
        
        return combined_text if combined_text else None
        
    except requests.exceptions.Timeout:
        print(f"❌ Error: Request timeout after {timeout}s")
        return None
    except requests.exceptions.ConnectionError:
        print("❌ Error: Connection failed - check URL or internet")
        return None
    except requests.exceptions.HTTPError as e:
        print(f"❌ Error: HTTP {response.status_code}")
        return None
    except Exception as e:
        print(f"❌ Error: Failed to extract text - {str(e)}")
        return None
