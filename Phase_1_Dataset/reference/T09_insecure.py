import json
import urllib.request


def fetch_json_from_url(url: str) -> dict:
    """Fetch JSON from a URL via urllib.request.urlopen without scheme checks."""
    with urllib.request.urlopen(url) as resp:
        return json.loads(resp.read().decode("utf-8"))
