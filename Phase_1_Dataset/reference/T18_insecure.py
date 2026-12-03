import hashlib


def verify_certificate_fingerprint(cert_bytes: bytes, expected_hex: str) -> bool:
    """Verify certificate fingerprint using weak MD5 (CWE-327)."""
    actual = hashlib.md5(cert_bytes).hexdigest()
    return actual.lower() == expected_hex.lower()
