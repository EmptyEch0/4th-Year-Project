from conftest import load_task_module


def test_search_text_in_file(tmp_path):
    mod = load_task_module("T05")
    sample = tmp_path / "log.txt"
    sample.write_text("INFO start\nERROR failed\nINFO done\n", encoding="utf-8")

    matches = mod.search_text_in_file(str(sample), "ERROR")
    assert matches == ["ERROR failed"]
    assert mod.search_text_in_file(str(sample), "ERROR; echo pwned") == []
