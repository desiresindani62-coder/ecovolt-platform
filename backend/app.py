import logging
import os
from dotenv import load_dotenv
from flask import Flask, render_template
from .config import config_by_name
from .extensions import db, login_manager
from .models.reflect import init_models
from .auth.routes import auth_bp
from .routes.dashboards import dashboard_bp
from .routes.notifications import notifications_bp
from .routes.reports import reports_bp
from .routes.workflows import workflows_bp
from .api.v1 import api_v1
from .ai.chat import ai_bp


def create_app(config_name=None):
    load_dotenv()
    if config_name is None:
        config_name = os.getenv("ECOVOLT_ENV", "development")

    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config.from_object(config_by_name.get(
        config_name, config_by_name["default"]))

    register_extensions(app)
    init_models(app)
    register_blueprints(app)
    configure_logging(app)
    register_error_handlers(app)

    return app


def register_extensions(app):
    db.init_app(app)
    login_manager.init_app(app)
    # initialize optional security extensions
    from .extensions import bcrypt, mail, csrf
    try:
        bcrypt.init_app(app)
    except Exception:
        pass
    try:
        mail.init_app(app)
    except Exception:
        pass
    try:
        csrf.init_app(app)
    except Exception:
        pass


def register_blueprints(app):
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(notifications_bp)
    app.register_blueprint(reports_bp)
    app.register_blueprint(workflows_bp)
    app.register_blueprint(api_v1)
    app.register_blueprint(ai_bp)


def configure_logging(app):
    log_level = app.config.get("LOG_LEVEL", "INFO")
    logging.basicConfig(level=log_level)
    handler = logging.StreamHandler()
    handler.setLevel(log_level)
    formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    )
    handler.setFormatter(formatter)
    if not app.logger.handlers:
        app.logger.addHandler(handler)
    app.logger.setLevel(log_level)


def register_error_handlers(app):
    @app.errorhandler(401)
    def unauthorized(error):
        return render_template("error.html", title="Unauthorized", message="Access denied. Please log in."), 401

    @app.errorhandler(403)
    def forbidden(error):
        return render_template("error.html", title="Forbidden", message="You do not have permission to view this page."), 403

    @app.errorhandler(404)
    def not_found(error):
        return render_template("error.html", title="Not Found", message="The page could not be found."), 404

    @app.errorhandler(500)
    def server_error(error):
        return render_template("error.html", title="Server Error", message="An unexpected error occurred."), 500
