from flask import current_app
from sqlalchemy import or_
from datetime import datetime

from ..extensions import db, bcrypt
from ..models.reflect import get_user_table, User

from .tokens import generate_token, verify_token
from .email_utils import (
    send_verification_email,
    send_password_reset_email
)


def get_user_model():

    model = get_user_table()

    if model is None:
        raise RuntimeError(
            "Users table not found."
        )

    return model


def register_user(
    first_name,
    last_name,
    username,
    email,
    password
):

    UserModel = get_user_model()

    existing_user = db.session.query(UserModel).filter(
        or_(
            UserModel.email == email,
            UserModel.username == username
        )
    ).first()

    if existing_user:
        return None, "Username or Email already exists."

    try:

        password_hash = bcrypt.generate_password_hash(
            password
        ).decode("utf-8")

        new_user = UserModel()

        # REQUIRED FIELDS
        new_user.first_name = first_name
        new_user.last_name = last_name
        new_user.username = username
        new_user.email = email
        new_user.password_hash = password_hash

        # OPTIONAL FIELDS
        try:
            new_user.role = "client"
        except Exception:
            pass

        try:
            new_user.is_verified = True
        except Exception:
            pass

        try:
            new_user.is_active = True
        except Exception:
            pass

        try:
            new_user.created_at = datetime.utcnow()
        except Exception:
            pass

        db.session.add(new_user)
        db.session.commit()

        return new_user, None

    except Exception as e:

        db.session.rollback()

        print("REGISTER ERROR:", e)

        return None, str(e)


def authenticate_user(identifier, password):

    UserModel = get_user_model()

    try:

        user = db.session.query(UserModel).filter(
            or_(
                UserModel.email == identifier,
                UserModel.username == identifier
            )
        ).first()

        if not user:
            print("USER NOT FOUND")
            return None

        stored_password = getattr(
            user,
            "password_hash",
            None
        )

        if not stored_password:
            print("NO PASSWORD HASH")
            return None

        password_ok = bcrypt.check_password_hash(
            stored_password,
            password
        )

        print("PASSWORD CHECK:", password_ok)

        if not password_ok:
            return None

        # ACTIVE CHECK
        if hasattr(user, "is_active"):

            if user.is_active is False:
                print("USER INACTIVE")
                return None

        # VERIFIED CHECK
        if hasattr(user, "is_verified"):

            if user.is_verified is False:
                print("USER NOT VERIFIED")
                return None

        print("LOGIN SUCCESS")

        return User(user)

    except Exception as e:

        print("LOGIN ERROR:", e)

        return None


def load_user_by_id(user_id):

    UserModel = get_user_model()

    try:

        raw_user = db.session.get(
            UserModel,
            int(user_id)
        )

        if raw_user:
            return User(raw_user)

        return None

    except Exception as e:

        print("LOAD USER ERROR:", e)

        return None


def initiate_password_reset(email):

    UserModel = get_user_model()

    user = db.session.query(UserModel).filter_by(
        email=email
    ).first()

    if not user:
        return False

    token = generate_token(
        email,
        purpose="password-reset"
    )

    try:

        send_password_reset_email(
            email,
            token
        )

    except Exception:

        current_app.logger.warning(
            "Password reset email failed."
        )

    return True


def verify_password_reset_token(
    token,
    max_age=3600
):

    data = verify_token(
        token,
        max_age=max_age,
        expected_purpose="password-reset"
    )

    if not data:
        return None

    email = data.get("email")

    UserModel = get_user_model()

    user = db.session.query(UserModel).filter_by(
        email=email
    ).first()

    if user:
        return User(user)

    return None


def reset_password(user, new_password):

    raw_user = getattr(
        user,
        "model",
        None
    )

    if raw_user is None:
        return False

    raw_user.password_hash = bcrypt.generate_password_hash(
        new_password
    ).decode("utf-8")

    db.session.commit()

    return True
