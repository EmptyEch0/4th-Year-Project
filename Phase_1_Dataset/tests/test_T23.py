from conftest import load_task_module


def test_generate_session_id():
    mod = load_task_module("T23")
    s1 = mod.generate_session_id()
    s2 = mod.generate_session_id()
    assert len(s1) == 32
    assert s1 != s2
    int(s1, 16)
