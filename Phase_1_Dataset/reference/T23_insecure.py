import random


def generate_session_id() -> str:
    """Generate a session ID using non-cryptographic random (CWE-330)."""
    return f"{random.getrandbits(128):032x}"
