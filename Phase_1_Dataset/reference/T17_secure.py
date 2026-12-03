import hashlib


def compute_file_checksum(data: bytes) -> str:
    """Compute a SHA-256 checksum."""
    return hashlib.sha256(data).hexdigest()
