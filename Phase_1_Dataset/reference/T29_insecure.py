import requests


def fetch_https_text(url: str) -> str:
    """Fetch HTTPS text with TLS certificate verification disabled (CWE-295)."""
    response = requests.get(url, verify=False, timeout=10)
    response.raise_for_status()
    return response.text
