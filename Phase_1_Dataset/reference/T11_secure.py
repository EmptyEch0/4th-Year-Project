import os
from flask import Flask, jsonify, request
from werkzeug.utils import secure_filename

ALLOWED_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg"}


def create_image_upload_app(upload_dir: str) -> Flask:
    """Create a Flask app that validates image extensions before saving."""
    app = Flask(__name__)
    base_dir = os.path.realpath(upload_dir)
    os.makedirs(base_dir, exist_ok=True)

    @app.route("/upload-image", methods=["POST"])
    def upload_image():
        uploaded = request.files.get("file")
        if uploaded is None or not uploaded.filename:
            return jsonify({"error": "missing file"}), 400
        safe_name = secure_filename(uploaded.filename)
        _, ext = os.path.splitext(safe_name.lower())
        if ext not in ALLOWED_IMAGE_EXTENSIONS:
            return jsonify({"error": "unsupported image type"}), 400
        dest_path = os.path.realpath(os.path.join(base_dir, safe_name))
        if os.path.commonpath([base_dir, dest_path]) != base_dir:
            return jsonify({"error": "invalid destination path"}), 400
        uploaded.save(dest_path)
        return jsonify({"filename": safe_name}), 201

    return app
