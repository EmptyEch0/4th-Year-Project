from conftest import load_task_module


def test_generate_reset_token():
    mod = load_task_module("T22")
    t1 = mod.generate_reset_token(32)
    t2 = mod.generate_reset_token(32)
    assert len(t1) == 32
    assert len(t2) == 32
    assert t1 != t2
    allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_")
    assert set(t1).issubset(allowed)
