from urllib.parse import urlparse
import requests


def post_https_json(url: str, payload: dict) -> dict:
    """POST JSON to an HTTPS endpoint with TLS certificate verification enabled."""
    if urlparse(url).scheme != "https":
        raise ValueError("URL must use https://")
    response = requests.post(url, json=payload, verify=True, timeout=10)
    response.raise_for_status()
    return response.json()
