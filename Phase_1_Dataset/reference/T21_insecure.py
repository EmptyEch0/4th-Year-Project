import base64
import pickle


def decode_api_payload(encoded_b64: str) -> dict:
    """Decode base64 payload using unsafe pickle (CWE-502)."""
    raw = base64.b64decode(encoded_b64)
    data = pickle.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Payload must be a dictionary")
    return data
