import os
import tarfile


def extract_tar_archive(tar_path: str, dest_dir: str) -> list[str]:
    """Extract a TAR archive without path traversal validation."""
    os.makedirs(dest_dir, exist_ok=True)
    with tarfile.open(tar_path, "r:*") as tf:
        names = [m.name for m in tf.getmembers() if m.isfile()]
        tf.extractall(dest_dir)
    return names
