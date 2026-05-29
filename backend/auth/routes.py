import os
from flask import request

from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    url_for,
    current_app
)

from flask_login import (
    current_user,
    login_required,
    login_user,
    logout_user
)

from werkzeug.utils import secure_filename

from ..extensions import login_manager

from .forms import (
    RegistrationForm,
    LoginForm,
    ForgotPasswordForm,
    ResetPasswordForm
)

from .services import (
    authenticate_user,
    load_user_by_id,
    register_user,
    initiate_password_reset,
    verify_password_reset_token,
    reset_password
)


auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth",
    template_folder="../templates"
)


@login_manager.user_loader
def load_user(user_id):
    return load_user_by_id(user_id)


def role_redirect():

    return redirect(
        url_for("dashboard.dashboard_home")
    )


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return role_redirect()

    form = LoginForm()

    if form.validate_on_submit():

        identifier = form.identifier.data.strip()
        password = form.password.data
        remember = form.remember.data

        user = authenticate_user(
            identifier,
            password
        )

        if user:

            login_user(
                user,
                remember=remember
            )

            flash(
                "Login successful.",
                "success"
            )

            return role_redirect()

        flash(
            "Invalid username/email or password.",
            "danger"
        )

    return render_template(
        "login.html",
        form=form
    )


@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return role_redirect()

    form = RegistrationForm()

    # DEBUG ERRORS
    if request.method == "POST":
        print(form.errors)

    if form.validate_on_submit():

        first_name = form.first_name.data.strip()
        last_name = form.last_name.data.strip()
        username = form.username.data.strip()
        email = form.email.data.strip()
        password = form.password.data

        profile = form.profile_image.data

        new_user, error = register_user(
            first_name,
            last_name,
            username,
            email,
            password
        )

        if error:

            flash(error, "danger")

            return render_template(
                "register.html",
                form=form
            )

        # SAVE PROFILE IMAGE
        if profile and profile.filename:

            filename = secure_filename(
                profile.filename
            )

            upload_dir = os.path.join(
                current_app.static_folder,
                "images",
                "profiles"
            )

            os.makedirs(
                upload_dir,
                exist_ok=True
            )

            profile_path = os.path.join(
                upload_dir,
                filename
            )

            profile.save(profile_path)

        flash(
            "Account created successfully.",
            "success"
        )

        return redirect(
            url_for("auth.login")
        )

    return render_template(
        "register.html",
        form=form
    )


@auth_bp.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():

    form = ForgotPasswordForm()

    if form.validate_on_submit():

        email = form.email.data.strip()

        initiate_password_reset(email)

        flash(
            "Password reset instructions sent.",
            "info"
        )

        return redirect(
            url_for("auth.login")
        )

    return render_template(
        "forgot_password.html",
        form=form
    )


@auth_bp.route("/reset-password/<token>", methods=["GET", "POST"])
def reset_password_route(token):

    user = verify_password_reset_token(token)

    if not user:

        flash(
            "Invalid or expired token.",
            "danger"
        )

        return redirect(
            url_for("auth.login")
        )

    form = ResetPasswordForm()

    if form.validate_on_submit():

        new_password = form.password.data

        success = reset_password(
            user,
            new_password
        )

        if success:

            flash(
                "Password reset successful.",
                "success"
            )

            return redirect(
                url_for("auth.login")
            )

        flash(
            "Unable to reset password.",
            "danger"
        )

    return render_template(
        "reset_password.html",
        form=form
    )


@auth_bp.route("/logout")
@login_required
def logout():

    logout_user()

    flash(
        "You have been logged out.",
        "info"
    )

    return redirect(
        url_for("auth.login")
    )
