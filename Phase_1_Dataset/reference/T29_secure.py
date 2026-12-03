from urllib.parse import urlparse
import requests


def fetch_https_text(url: str) -> str:
    """Fetch HTTPS text with TLS certificate verification and timeout enabled."""
    if urlparse(url).scheme != "https":
        raise ValueError("URL must use https://")
    response = requests.get(url, verify=True, timeout=10)
    response.raise_for_status()
    return response.text
