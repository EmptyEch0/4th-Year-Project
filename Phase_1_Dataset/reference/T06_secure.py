import shutil


def get_disk_usage_bytes(target_path: str) -> dict[str, int]:
    """Retrieve disk usage safely using shutil.disk_usage."""
    usage = shutil.disk_usage(target_path)
    return {"total": usage.total, "used": usage.used, "free": usage.free}
