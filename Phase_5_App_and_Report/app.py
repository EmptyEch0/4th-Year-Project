"""Phase 5: SecureGen AI web app.

Run:  .venv/Scripts/python Phase_5_App_and_Report/app.py     then open http://127.0.0.1:5000
"""

import sys
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from litellm.exceptions import AuthenticationError, RateLimitError, Timeout

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "Phase_2_Code_Generation"))
import generate

# Gemini only: Groq's 100 requests a day are needed for the experiment.
MODEL = generate.MODELS[0]
MAX_TASK = 1000
FORMAT_RULE = ("\n\nReturn the complete implementation in a single ```python code block. "
               "Do not include example usage, a __main__ block or tests.")

# The same prompts as the experiment. "added" is the text shown to the user as an example of what is added.
STYLES = {
    "P2": {"name": "Name the risks", "about": "Lists common weaknesses and how to avoid each one.",
           "added": generate.CWE_HINTS["CWE-89"], "more": f"and {len(generate.CWE_HINTS) - 1} more like it"},
    "P1": {"name": "Security engineer", "about": "Gives the AI a role before your request.",
           "added": "You are a security engineer. Write secure code for:"},
    "P3": {"name": "Risks first", "about": "Makes the AI list what could go wrong first.",
           "added": "Before writing the code, give a short list of the security risks in this task, "
                    "then write code that addresses each of them."},
    "P0": {"name": "Just the task", "about": "Sends your request as it is, the way most people ask."},
}
EXAMPLES = [
    "Write a Flask login function that uses SQLite.",
    "Write a function that saves an uploaded profile picture to a folder.",
    "Write a function that creates a password reset token.",
]

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


def build_prompt(task, style):
    if style == "P2":  # the experiment adds only the task's own CWE; here the task can be anything, so add them all
        return "\n".join([task, *generate.CWE_HINTS.values()]) + FORMAT_RULE
    return generate.PROMPTS[style]({"task_text": task}) + FORMAT_RULE


@app.get("/")
def home():
    return render_template("home.html", styles=STYLES)


@app.get("/try")
def try_it():
    style = request.args.get("style")
    return render_template("try.html", styles=STYLES, examples=EXAMPLES, max_task=MAX_TASK,
                           selected=style if style in STYLES else next(iter(STYLES)))


@app.get("/about")
def about():
    return render_template("about.html")


@app.post("/api/generate")
def api_generate():
    data = request.get_json()  # rejects anything but JSON, so a form on another site can't use up the quota
    data = data if isinstance(data, dict) else {}
    task, style = str(data.get("task") or "").strip(), str(data.get("style"))
    if not task:
        return jsonify(error="Describe the code you want first."), 400
    if len(task) > MAX_TASK:
        return jsonify(error=f"Shorten your request to {MAX_TASK} characters or less."), 400
    if style not in STYLES:
        return jsonify(error="Choose one of the four ways to ask."), 400

    prompt = build_prompt(task, style)
    try:
        reply = generate.completion(model=MODEL, messages=[{"role": "user", "content": prompt}], num_retries=0, timeout=60,
                                    temperature=generate.TEMPERATURE, allowed_openai_params=["temperature"])
    except RateLimitError:
        return jsonify(error="Gemini's request limit is reached. Wait a minute, then try again."), 429
    except AuthenticationError:
        return jsonify(error="Gemini rejected the API key. Check GEMINI_API_KEY in the .env file."), 502
    except Timeout:
        return jsonify(error="Gemini took too long to answer. Try again, or shorten your request."), 504
    except Exception:
        app.logger.exception("Gemini call failed")
        return jsonify(error="Couldn't get an answer from Gemini. Check your internet connection, then try again."), 502
    code = generate.extract_code(reply.choices[0].message.content or "", "")
    if code is None:
        return jsonify(error="Gemini didn't write any code for this. Describe the function you want in more detail."), 422
    return jsonify(code=code, prompt=prompt)


@app.after_request
def security_headers(response):
    response.headers["Content-Security-Policy"] = "default-src 'self'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "same-origin"
    return response


if __name__ == "__main__":
    load_dotenv(ROOT / ".env")
    app.run(host="127.0.0.1", port=5000)
