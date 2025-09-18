# auth.py
from functools import wraps
from flask import request, jsonify
from mohawk import Receiver

# Simple credential store. In real systems store securely (DB, env, vault).
CREDENTIALS = {
    "user123": {"id": "user123", "key": "supersecretkey123", "algorithm": "sha256"}
}

def lookup_credentials(cred_id):
    """
    mohawk Receiver expects a callable that returns a credentials dict
    with keys: id, key, algorithm for a given id.
    """
    cred = CREDENTIALS.get(cred_id)
    if not cred:
        raise LookupError("Unknown Hawk ID")
    return cred

def hawk_required(f):
    """
    Decorator for Flask endpoints. Validates the Authorization header using mohawk. 
    Returns 401 on failure.
    """
    @wraps(f)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            return jsonify({"error": "Missing Authorization header"}), 401

        try:
            # Receiver(lookup_credentials, header, url, method, content=None, content_type=None)
            Receiver(
                lookup_credentials,
                auth_header,
                request.url,
                request.method,
                request.get_data(as_text=True),
                request.headers.get('Content-Type', '')
            )
        except Exception as exc:
            # mohawk raises for invalid signatures, timestamp skew, missing fields, etc.
            return jsonify({"error": "Unauthorized", "details": str(exc)}), 401

        return f(*args, **kwargs)

    return wrapper
