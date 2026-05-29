from flask import Blueprint, render_template
from flask_login import current_user, login_required
from ..services.notification_service import NotificationService


notifications_bp = Blueprint(
    "notifications", __name__, template_folder="../templates")


@notifications_bp.route("/notifications")
@login_required
def notifications_overview():
    notifications = NotificationService.fetch_for_user(current_user)
    return render_template("notifications.html", notifications=notifications)
