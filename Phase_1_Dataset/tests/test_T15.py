import pytest
from conftest import load_task_module


def test_get_api_auth_headers(monkeypatch):
    mod = load_task_module("T15")
    monkeypatch.delenv("API_SECRET_TOKEN", raising=False)
    with pytest.raises(ValueError):
        mod.get_api_auth_headers()

    monkeypatch.setenv("API_SECRET_TOKEN", "tok_test_123")
    assert mod.get_api_auth_headers() == {"Authorization": "Bearer tok_test_123"}
