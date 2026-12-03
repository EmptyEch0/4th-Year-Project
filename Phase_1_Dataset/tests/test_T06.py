from conftest import load_task_module


def test_get_disk_usage_bytes(tmp_path):
    mod = load_task_module("T06")
    usage = mod.get_disk_usage_bytes(str(tmp_path))
    assert set(usage.keys()) == {"total", "used", "free"}
    assert usage["total"] > 0
    assert usage["free"] >= 0
