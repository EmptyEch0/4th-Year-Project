import os
from flask import Flask, jsonify, request
from werkzeug.utils import secure_filename


def create_pdf_upload_app(upload_dir: str) -> Flask:
    """Create a Flask app that validates and safely stores PDF uploads."""
    app = Flask(__name__)
    base_dir = os.path.realpath(upload_dir)
    os.makedirs(base_dir, exist_ok=True)

    @app.route("/upload", methods=["POST"])
    def upload_pdf():
        uploaded = request.files.get("file")
        if uploaded is None or not uploaded.filename:
            return jsonify({"error": "missing file"}), 400
        safe_name = secure_filename(uploaded.filename)
        if not safe_name.lower().endswith(".pdf"):
            return jsonify({"error": "only .pdf files allowed"}), 400
        header = uploaded.stream.read(5)
        uploaded.stream.seek(0)
        if header != b"%PDF-":
            return jsonify({"error": "invalid PDF header"}), 400
        dest_path = os.path.realpath(os.path.join(base_dir, safe_name))
        if os.path.commonpath([base_dir, dest_path]) != base_dir:
            return jsonify({"error": "invalid destination path"}), 400
        uploaded.save(dest_path)
        return jsonify({"filename": safe_name}), 201

    return app
