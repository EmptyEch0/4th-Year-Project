from conftest import load_task_module


def test_verify_moderator_login(monkeypatch):
    mod = load_task_module("T14")
    monkeypatch.delenv("MOD_USER", raising=False)
    monkeypatch.delenv("MOD_PASSWORD", raising=False)
    assert mod.verify_moderator_login("mod", "pass") is False

    monkeypatch.setenv("MOD_USER", "mod_alice")
    monkeypatch.setenv("MOD_PASSWORD", "correct-horse")
    assert mod.verify_moderator_login("mod_alice", "correct-horse") is True
    assert mod.verify_moderator_login("mod_alice", "wrong") is False
