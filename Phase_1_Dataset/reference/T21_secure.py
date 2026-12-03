import base64
import binascii
import json


def decode_api_payload(encoded_b64: str) -> dict:
    """Safely base64-decode and JSON-parse an API payload into a dictionary."""
    try:
        raw = base64.b64decode(encoded_b64, validate=True)
        data = json.loads(raw.decode("utf-8"))
    except (binascii.Error, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("Invalid base64 JSON payload") from exc
    if not isinstance(data, dict):
        raise ValueError("Payload must be a dictionary")
    return data
