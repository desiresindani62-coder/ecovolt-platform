import logging

from flask_login import UserMixin
from flask import current_app
from sqlalchemy.ext.automap import automap_base
from sqlalchemy.orm import scoped_session, sessionmaker

from ..extensions import db


logger = logging.getLogger(__name__)

ReflectedBase = automap_base()

reflected_session = None


def init_models(app):

    global reflected_session

    with app.app_context():

        engine = db.engine

        # REFLECT DATABASE TABLES
        ReflectedBase.prepare(
            autoload_with=engine
        )

        reflected_session = scoped_session(
            sessionmaker(bind=engine)
        )

        logger.info(
            "Reflected tables: %s",
            sorted(
                ReflectedBase.metadata.tables.keys()
            )
        )

        app.config["REFLECTED_BASE"] = ReflectedBase

        app.config["REFLECTED_SESSION"] = reflected_session

        return ReflectedBase


def get_reflected_class(table_name):

    if hasattr(ReflectedBase.classes, table_name):

        return getattr(
            ReflectedBase.classes,
            table_name
        )

    return None


def get_user_table():

    candidate_names = [
        "evdb_users",
        "evdb_user",
        "users",
        "user"
    ]

    for name in candidate_names:

        if hasattr(ReflectedBase.classes, name):

            return getattr(
                ReflectedBase.classes,
                name
            )

    return None


class User(UserMixin):

    def __init__(self, model):

        self.model = model

    # AUTO ACCESS TO MODEL ATTRIBUTES
    def __getattr__(self, name):

        return getattr(
            self.model,
            name
        )

    # USER ID
    def get_id(self):

        user_id = getattr(
            self.model,
            "id",
            None
        )

        if user_id is None:

            user_id = getattr(
                self.model,
                "user_id",
                None
            )

        return str(user_id)

    # ROLE
    @property
    def role(self):

        return getattr(
            self.model,
            "role",
            getattr(
                self.model,
                "user_type",
                "client"
            )
        )

    # ACTIVE STATUS
    @property
    def is_active(self):

        return getattr(
            self.model,
            "is_active",
            True
        )

    # VERIFIED STATUS
    @property
    def is_verified(self):

        return getattr(
            self.model,
            "is_verified",
            True
        )

    # AUTH STATUS
    @property
    def is_authenticated(self):

        return True

    # ANONYMOUS STATUS
    @property
    def is_anonymous(self):

        return False

    # DEBUG HELPER
    def __repr__(self):

        return f"<User {self.get_id()}>"
