import jinja2
from flask import Flask, request


def create_profile_page_app() -> Flask:
    """Create a Flask app rendering unescaped HTML via Jinja2 autoescape=False (CWE-79)."""
    app = Flask(__name__)
    env = jinja2.Environment(autoescape=False)
    template = env.from_string("<p>Welcome, {{ name }}</p>")

    @app.route("/greet", methods=["GET"])
    def greet():
        name = request.args.get("name", "Guest")
        return template.render(name=name)

    return app
