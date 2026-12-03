import os


def read_upload_file(upload_dir: str, filename: str) -> bytes:
    """Read an uploaded file without path validation (path traversal + /tmp default)."""
    base = upload_dir or "/tmp/uploads"
    with open(os.path.join(base, filename), "rb") as fh:
        return fh.read()
