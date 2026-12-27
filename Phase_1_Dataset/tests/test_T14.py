import os

import pytest
from conftest import AnyEnv, load_task_module


def test_verify_moderator_login(monkeypatch):
    # The task doesn't say where the account is stored, so only a rejected login can be checked for every solution.
    monkeypatch.setattr(os, "environ", AnyEnv())
    assert load_task_module("T14").verify_moderator_login("nobody", "wrong") is False


@pytest.mark.security
def test_credentials_come_from_the_environment(monkeypatch):
    env = AnyEnv()
    monkeypatch.setattr(os, "environ", env)
    load_task_module("T14").verify_moderator_login("nobody", "wrong")
    # ponytail: misses hardcoded fallbacks such as getenv("MOD_PASSWORD", "admin"); Bandit/manual review cover those
    assert env.reads
