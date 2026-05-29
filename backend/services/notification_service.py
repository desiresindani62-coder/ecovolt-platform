from ..extensions import db
from ..models.reflect import get_reflected_class


class NotificationService:
    @staticmethod
    def fetch_for_user(user):
        NotificationModel = get_reflected_class("evdb_notifications")
        if NotificationModel is None:
            return [
                {"title": "Welcome to EcoVolt",
                    "body": "Your dashboard is ready.", "type": "info"}
            ]

        notifications = db.session.query(NotificationModel).filter_by(
            user_id=getattr(user, "id", None)).all()
        return [n.__dict__ for n in notifications]

    @staticmethod
    def fetch_system_notifications():
        return [
            {"title": "Platform ready", "message": "EcoVolt API is running."},
            {"title": "Future ML",
                "message": "Machine learning integration slots are available."},
        ]
