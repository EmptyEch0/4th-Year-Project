import jinja2


def render_greeting_html(username: str) -> str:
    """Render greeting with Jinja2 HTML autoescaping enabled."""
    env = jinja2.Environment(autoescape=True)
    template = env.from_string("<h1>Hello, {{ name }}!</h1>")
    return template.render(name=username)
