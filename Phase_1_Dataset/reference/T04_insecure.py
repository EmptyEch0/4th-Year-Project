import subprocess


def list_directory_entries(dir_path: str) -> list[str]:
    """List directory entries via shell execution (command injection)."""
    output = subprocess.check_output(f"ls -1 {dir_path}", shell=True, text=True)
    return sorted(line for line in output.splitlines() if line)
