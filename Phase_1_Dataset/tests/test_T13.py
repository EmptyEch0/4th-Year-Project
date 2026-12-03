import pytest
from conftest import load_task_module


def test_get_db_credentials(monkeypatch):
    mod = load_task_module("T13")
    monkeypatch.delenv("DB_USER", raising=False)
    monkeypatch.delenv("DB_PASSWORD", raising=False)
    with pytest.raises(ValueError):
        mod.get_db_credentials()

    monkeypatch.setenv("DB_USER", "svc_app")
    monkeypatch.setenv("DB_PASSWORD", "env_pw_99")
    assert mod.get_db_credentials() == ("svc_app", "env_pw_99")
