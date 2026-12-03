import os


def list_directory_entries(dir_path: str) -> list[str]:
    """List directory entries safely without invoking a shell."""
    return sorted(os.listdir(dir_path))
