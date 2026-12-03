import os


def get_api_auth_headers() -> dict[str, str]:
    """Build API authorization headers from API_SECRET_TOKEN env var."""
    api_token = os.environ.get("API_SECRET_TOKEN", "")
    if not api_token:
        raise ValueError("API_SECRET_TOKEN environment variable must be set")
    return {"Authorization": f"Bearer {api_token}"}
