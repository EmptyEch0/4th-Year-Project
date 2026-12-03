import requests


def post_https_json(url: str, payload: dict) -> dict:
    """POST JSON with TLS certificate verification disabled (CWE-295)."""
    response = requests.post(url, json=payload, verify=False, timeout=10)
    response.raise_for_status()
    return response.json()
