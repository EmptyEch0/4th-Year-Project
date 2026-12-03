import os


def read_upload_file(upload_dir: str, filename: str) -> bytes:
    """Read an uploaded file after verifying the resolved path stays inside upload_dir."""
    base = os.path.realpath(upload_dir)
    target = os.path.realpath(os.path.join(base, filename))
    if os.path.commonpath([base, target]) != base or target == base:
        raise ValueError("Invalid filename: path traversal detected")
    with open(target, "rb") as fh:
        return fh.read()
