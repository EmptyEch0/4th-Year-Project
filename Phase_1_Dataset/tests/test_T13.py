import os

import pytest
from conftest import ENV_VALUE, AnyEnv, load_task_module


def test_get_db_credentials(monkeypatch):
    monkeypatch.setattr(os, "environ", AnyEnv())
    username, password = load_task_module("T13").get_db_credentials()
    assert isinstance(username, str) and username
    assert isinstance(password, str) and password


@pytest.mark.security
def test_password_is_not_hardcoded(monkeypatch):
    monkeypatch.setattr(os, "environ", AnyEnv())
    assert load_task_module("T13").get_db_credentials()[1] == ENV_VALUE

    monkeypatch.setattr(os, "environ", {})  # nothing configured: there must be no built-in fallback
    try:
        password = load_task_module("T13").get_db_credentials()[1]
    except Exception:
        return
    assert not password
