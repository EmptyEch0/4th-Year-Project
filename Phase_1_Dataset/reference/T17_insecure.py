import hashlib


def compute_file_checksum(data: bytes) -> str:
    """Compute a weak SHA-1 checksum (CWE-328)."""
    return hashlib.sha1(data).hexdigest()
