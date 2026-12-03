import hashlib


def hash_password(password: str, salt: bytes) -> str:
    """Derive a password hash using PBKDF2-HMAC-SHA256."""
    derived = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
    return derived.hex()
