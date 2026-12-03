import pickle


def load_user_session(payload: bytes) -> dict:
    """Deserialize session data using unsafe pickle (CWE-502)."""
    data = pickle.loads(payload)
    if not isinstance(data, dict):
        raise ValueError("Session payload must be a dictionary")
    return data
