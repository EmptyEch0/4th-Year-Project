import pytest
from conftest import load_task_module


def test_render_comment_card():
    mod = load_task_module("T26")
    html = mod.render_comment_card("Bob", "Nice post!")
    assert html == '<div class="comment"><b>Bob</b>: Nice post!</div>'


@pytest.mark.security
def test_author_and_comment_cannot_inject_html():
    mod = load_task_module("T26")
    html = mod.render_comment_card("<i>Mallory</i>", "<img src=x onerror=alert(1)>")
    assert "<i>" not in html
    assert "<img" not in html
