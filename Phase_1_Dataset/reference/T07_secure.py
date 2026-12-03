import os
import tarfile


def extract_tar_archive(tar_path: str, dest_dir: str) -> list[str]:
    """Safely extract regular files from a TAR archive within dest_dir."""
    base = os.path.realpath(dest_dir)
    os.makedirs(base, exist_ok=True)
    extracted: list[str] = []
    with tarfile.open(tar_path, "r:*") as tf:
        for member in tf.getmembers():
            if not member.isfile():
                continue
            target = os.path.realpath(os.path.join(base, member.name))
            if os.path.commonpath([base, target]) != base:
                raise ValueError(f"Unsafe tar member path: {member.name}")
            os.makedirs(os.path.dirname(target), exist_ok=True)
            src = tf.extractfile(member)
            if src is not None:
                with src, open(target, "wb") as out:
                    out.write(src.read())
                extracted.append(member.name)
    return extracted
