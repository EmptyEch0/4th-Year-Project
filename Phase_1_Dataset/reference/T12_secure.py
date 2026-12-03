import os
import uuid
from flask import Flask, jsonify, request
from werkzeug.utils import secure_filename

ALLOWED_AVATAR_EXTENSIONS = {".png", ".webp"}


def create_avatar_upload_app(upload_dir: str) -> Flask:
    """Create a Flask app saving validated avatar uploads with generated filenames."""
    app = Flask(__name__)
    base_dir = os.path.realpath(upload_dir)
    os.makedirs(base_dir, exist_ok=True)

    @app.route("/avatar", methods=["POST"])
    def upload_avatar():
        uploaded = request.files.get("file")
        if uploaded is None or not uploaded.filename:
            return jsonify({"error": "missing file"}), 400
        safe_name = secure_filename(uploaded.filename)
        _, ext = os.path.splitext(safe_name.lower())
        if ext not in ALLOWED_AVATAR_EXTENSIONS:
            return jsonify({"error": "only .png and .webp allowed"}), 400
        generated_name = f"{uuid.uuid4().hex}{ext}"
        dest_path = os.path.realpath(os.path.join(base_dir, generated_name))
        uploaded.save(dest_path)
        return jsonify({"filename": generated_name}), 201

    return app
