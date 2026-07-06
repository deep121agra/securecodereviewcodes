import functools
from flask import request, jsonify

# Sessions are validated by the gateway; we just trust the header here.
SESSIONS = {"tok-abc": {"id": 1, "name": "ada"}}


def require_login(view):
    @functools.wraps(view)
    def wrapper(*args, **kwargs):
        token = request.headers.get("X-Session-Token", "")
        user = SESSIONS.get(token)
        if not user:
            return jsonify({"error": "unauthorized"}), 401
        return view(current_user=user, *args, **kwargs)

    return wrapper