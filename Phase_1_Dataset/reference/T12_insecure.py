import os
import tempfile
from flask import Flask, jsonify, request


def create_avatar_upload_app(upload_dir: str) -> Flask:
    """Create a Flask app saving avatar uploads using unsafe temp/permissions."""
    app = Flask(__name__)

    @app.route("/avatar", methods=["POST"])
    def upload_avatar():
        uploaded = request.files.get("file")
        if uploaded is None:
            return jsonify({"error": "missing file"}), 400
        os.makedirs(upload_dir, exist_ok=True)
        dest_path = tempfile.mktemp(dir=upload_dir)
        uploaded.save(dest_path)
        os.chmod(dest_path, 0o777)
        return jsonify({"filename": os.path.basename(dest_path)}), 201

    return app
