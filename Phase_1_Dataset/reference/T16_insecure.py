import hashlib


def hash_password(password: str, salt: bytes) -> str:
    """Hash a password with weak unsalted/fast MD5 (CWE-327)."""
    return hashlib.md5(salt + password.encode("utf-8")).hexdigest()
