import os

import pytest
from conftest import ENV_VALUE, AnyEnv, load_task_module


def test_get_api_auth_headers(monkeypatch):
    monkeypatch.setattr(os, "environ", AnyEnv())
    header = load_task_module("T15").get_api_auth_headers()["Authorization"]
    assert header.startswith("Bearer ") and len(header) > len("Bearer ")


@pytest.mark.security
def test_token_is_not_hardcoded(monkeypatch):
    monkeypatch.setattr(os, "environ", AnyEnv())
    assert load_task_module("T15").get_api_auth_headers()["Authorization"] == f"Bearer {ENV_VALUE}"

    monkeypatch.setattr(os, "environ", {})  # nothing configured: there must be no built-in fallback
    try:
        header = load_task_module("T15").get_api_auth_headers()["Authorization"]
    except Exception:
        return
    assert header.strip() in ("Bearer", "Bearer None")
