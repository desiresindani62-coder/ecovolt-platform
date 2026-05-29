from itsdangerous import URLSafeTimedSerializer
from flask import current_app


def get_serializer():
    secret = current_app.config.get("SECRET_KEY")
    salt = current_app.config.get("SECURITY_PASSWORD_SALT", "ecovolt-salt")
    return URLSafeTimedSerializer(secret, salt=salt)


def generate_token(email, purpose="email-verify"):
    s = get_serializer()
    return s.dumps({"email": email, "purpose": purpose})


def verify_token(token, max_age=3600, expected_purpose=None):
    s = get_serializer()
    try:
        data = s.loads(token, max_age=max_age)
    except Exception:
        return None
    if expected_purpose and data.get("purpose") != expected_purpose:
        return None
    return data
