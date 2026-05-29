from flask import render_template, current_app
from ..extensions import mail
from flask_mail import Message


def send_email(subject, recipients, template_name, **context):
    msg = Message(subject=subject, recipients=recipients)
    # Plain-text fallback + html template
    msg.body = render_template(template_name + ".txt", **context)
    msg.html = render_template(template_name + ".html", **context)
    mail.send(msg)


def send_verification_email(user_email, token):
    verify_url = f"{current_app.config.get('FRONTEND_URL', 'http://localhost:5000')}/auth/verify-email/{token}"
    send_email(
        subject="Verify your EcoVolt account",
        recipients=[user_email],
        template_name="emails/verify_email",
        verify_url=verify_url
    )


def send_password_reset_email(user_email, token):
    reset_url = f"{current_app.config.get('FRONTEND_URL', 'http://localhost:5000')}/auth/reset-password/{token}"
    send_email(
        subject="EcoVolt password reset",
        recipients=[user_email],
        template_name="emails/reset_password",
        reset_url=reset_url
    )
