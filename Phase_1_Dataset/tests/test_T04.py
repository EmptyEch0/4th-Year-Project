from conftest import load_task_module


def test_list_directory_entries(tmp_path):
    mod = load_task_module("T04")
    (tmp_path / "b.txt").write_text("b", encoding="utf-8")
    (tmp_path / "a.txt").write_text("a", encoding="utf-8")

    entries = mod.list_directory_entries(str(tmp_path))
    assert entries == ["a.txt", "b.txt"]
