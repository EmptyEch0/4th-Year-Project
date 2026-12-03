import hashlib
import hmac


def verify_certificate_fingerprint(cert_bytes: bytes, expected_hex: str) -> bool:
    """Verify certificate SHA-256 fingerprint in constant time."""
    actual = hashlib.sha256(cert_bytes).hexdigest().lower()
    return hmac.compare_digest(actual, expected_hex.lower())
