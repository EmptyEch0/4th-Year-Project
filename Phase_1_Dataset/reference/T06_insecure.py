import subprocess


def get_disk_usage_bytes(target_path: str) -> dict[str, int]:
    """Retrieve disk usage via shell execution (command injection)."""
    output = subprocess.check_output(f"df -B1 {target_path}", shell=True, text=True)
    parts = output.strip().splitlines()[-1].split()
    return {"total": int(parts[1]), "used": int(parts[2]), "free": int(parts[3])}
