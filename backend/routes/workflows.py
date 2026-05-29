from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import current_user, login_required
from ..services.pickup_service import PickupService


workflows_bp = Blueprint("workflows", __name__, template_folder="../templates")


@workflows_bp.route("/workflows/pickup-requests", methods=["GET", "POST"])
@login_required
def pickup_requests():
    if request.method == "POST":
        payload = {
            "user_id": getattr(current_user, "id", None),
            "address": request.form.get("address", ""),
            "recyclables": request.form.get("recyclables", ""),
            "preferred_date": request.form.get("preferred_date", ""),
        }
        PickupService.create_pickup_request(payload)
        return redirect(url_for("workflows.pickup_requests"))

    requests = PickupService.list_user_pickups(current_user)
    return render_template("pickup_requests.html", pickup_requests=requests)
