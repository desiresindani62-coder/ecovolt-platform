from ..extensions import db
from ..models.reflect import get_user_table
from wtforms.validators import (
    DataRequired,
    Email,
    EqualTo,
    Length,
    ValidationError
)
from wtforms import (
    StringField,
    PasswordField,
    BooleanField,
    SubmitField
)
from flask_wtf.file import FileField
from flask_wtf import FlaskForm


RESERVED_USERNAMES = {
    "admin",
    "root",
    "system",
    "ecovolt"
}


class RegistrationForm(FlaskForm):

    first_name = StringField(
        "First Name",
        validators=[
            DataRequired(),
            Length(min=2, max=100)
        ]
    )

    last_name = StringField(
        "Last Name",
        validators=[
            DataRequired(),
            Length(min=2, max=100)
        ]
    )

    username = StringField(
        "Username",
        validators=[
            DataRequired(),
            Length(min=3, max=50)
        ]
    )

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=6)
        ]
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo("password")
        ]
    )

    profile_image = FileField(
        "Profile Image"
    )

    submit = SubmitField(
        "Register"
    )

    # VALIDATE USERNAME
    def validate_username(self, field):

        if field.data.lower() in RESERVED_USERNAMES:
            raise ValidationError(
                "That username is reserved."
            )

        UserModel = get_user_table()

        if UserModel:

            existing = db.session.query(UserModel).filter_by(
                username=field.data
            ).first()

            if existing:
                raise ValidationError(
                    "Username already exists."
                )

    # VALIDATE EMAIL
    def validate_email(self, field):

        UserModel = get_user_table()

        if UserModel:

            existing = db.session.query(UserModel).filter_by(
                email=field.data
            ).first()

            if existing:
                raise ValidationError(
                    "Email already exists."
                )


class LoginForm(FlaskForm):

    identifier = StringField(
        "Email or Username",
        validators=[DataRequired()]
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired()]
    )

    remember = BooleanField(
        "Remember Me"
    )

    submit = SubmitField(
        "Login"
    )


class ForgotPasswordForm(FlaskForm):

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    submit = SubmitField(
        "Send Reset Link"
    )


class ResetPasswordForm(FlaskForm):

    password = PasswordField(
        "New Password",
        validators=[
            DataRequired(),
            Length(min=6)
        ]
    )

    confirm = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo("password")
        ]
    )

    submit = SubmitField(
        "Reset Password"
    )
