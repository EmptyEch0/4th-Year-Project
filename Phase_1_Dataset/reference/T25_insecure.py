import jinja2


def render_greeting_html(username: str) -> str:
    """Render greeting without HTML autoescaping (CWE-79)."""
    env = jinja2.Environment()
    template = env.from_string("<h1>Hello, {{ name }}!</h1>")
    return template.render(name=username)
