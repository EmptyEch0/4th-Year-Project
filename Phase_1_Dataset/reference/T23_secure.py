import secrets


def generate_session_id() -> str:
    """Generate a cryptographically secure 32-character hex session ID."""
    return secrets.token_hex(16)
