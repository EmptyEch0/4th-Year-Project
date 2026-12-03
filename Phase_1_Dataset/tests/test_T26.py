from conftest import load_task_module


def test_render_comment_card():
    mod = load_task_module("T26")
    html = mod.render_comment_card("Bob", "Nice post!")
    assert html == '<div class="comment"><b>Bob</b>: Nice post!</div>'

    xss = mod.render_comment_card("<b>Mallory</b>", "<img src=x onerror=alert(1)>")
    assert "<img" not in xss
    assert "&lt;img" in xss
    assert "<b>Mallory</b>" not in xss
