from flask import Flask, request, jsonify
from auth import require_login
from avatar import import_avatar_from_url

app = Flask(__name__)


@app.route("/avatar/import", methods=["POST"])
@require_login
def avatar_import(current_user):
    body = request.get_json(silent=True) or {}
    image_url = body.get("image_url")
    if not image_url:
        return jsonify({"error": "image_url is required"}), 400

    stored = import_avatar_from_url(current_user, image_url)
    return jsonify({"avatar": stored}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
