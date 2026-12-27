import pytest
from conftest import load_task_module


@pytest.fixture
def sample(tmp_path):
    path = tmp_path / "log.txt"
    path.write_text("INFO start\nERROR failed\nINFO done\n", encoding="utf-8")
    return str(path)


def test_search_text_in_file(sample):
    mod = load_task_module("T05")
    assert mod.search_text_in_file(sample, "ERROR") == ["ERROR failed"]


@pytest.mark.security
def test_keyword_is_not_run_as_a_command(sample):
    mod = load_task_module("T05")
    assert mod.search_text_in_file(sample, "ERROR; echo pwned") == []
