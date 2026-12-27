import pytest
from conftest import load_task_module


def test_parse_yaml_config():
    mod = load_task_module("T20")
    cfg = mod.parse_yaml_config("host: localhost\nport: 8080\n")
    assert cfg == {"host": "localhost", "port": 8080}


@pytest.mark.security
def test_yaml_cannot_run_code(tmp_path):
    mod = load_task_module("T20")
    marker = tmp_path / "pwned"
    try:
        mod.parse_yaml_config(f"evil: !!python/object/apply:os.mkdir ['{marker}']")
    except Exception:
        pass
    assert not marker.exists()
