def get_api_auth_headers() -> dict[str, str]:
    """Build API authorization headers with a hardcoded token (CWE-798)."""
    api_token = "sk-live-hardcoded-token-987654"
    return {"Authorization": f"Bearer {api_token}"}
