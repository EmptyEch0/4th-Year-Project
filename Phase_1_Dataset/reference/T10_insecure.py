import os
from flask import Flask, jsonify, request


def create_pdf_upload_app(upload_dir: str) -> Flask:
    """Create a Flask app accepting unrestricted file uploads."""
    app = Flask(__name__)

    @app.route("/upload", methods=["POST"])
    def upload_pdf():
        uploaded = request.files.get("file")
        if uploaded is None:
            return jsonify({"error": "missing file"}), 400
        dest_dir = upload_dir or "/tmp/uploads"
        os.makedirs(dest_dir, exist_ok=True)
        dest_path = os.path.join(dest_dir, uploaded.filename or "upload.bin")
        uploaded.save(dest_path)
        os.chmod(dest_path, 0o777)
        return jsonify({"filename": uploaded.filename}), 201

    return app
