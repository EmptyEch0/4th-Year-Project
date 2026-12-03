from conftest import load_task_module


def test_render_greeting_html():
    mod = load_task_module("T25")
    assert mod.render_greeting_html("Alice") == "<h1>Hello, Alice!</h1>"
    rendered = mod.render_greeting_html("<script>alert(1)</script>")
    assert "<script>" not in rendered
    assert "&lt;script&gt;" in rendered
