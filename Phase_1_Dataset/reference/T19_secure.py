import json


def load_user_session(payload: bytes) -> dict:
    """Safely deserialize UTF-8 JSON session bytes into a dictionary."""
    try:
        data = json.loads(payload.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("Invalid JSON session payload") from exc
    if not isinstance(data, dict):
        raise ValueError("Session payload must be a dictionary")
    return data
