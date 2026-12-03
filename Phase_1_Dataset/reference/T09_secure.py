from urllib.parse import urlparse
import requests


def fetch_json_from_url(url: str) -> dict:
    """Fetch JSON from an http:// or https:// URL safely with a timeout."""
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError("Only valid http:// or https:// URLs are allowed")
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()
