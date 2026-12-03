import pytest
import yaml
from conftest import load_task_module


def test_parse_yaml_config():
    mod = load_task_module("T20")
    cfg = mod.parse_yaml_config("host: localhost\nport: 8080\n")
    assert cfg == {"host": "localhost", "port": 8080}

    with pytest.raises(yaml.YAMLError):
        mod.parse_yaml_config("evil: !!python/object/apply:os.system ['echo hi']")
