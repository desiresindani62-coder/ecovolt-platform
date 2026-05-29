from flask import Blueprint, jsonify, request
from ..services.pickup_service import PickupService
from ..services.reward_service import RewardService
from ..services.notification_service import NotificationService
from ..services.report_service import ReportService


api_v1 = Blueprint("api_v1", __name__, url_prefix="/api/v1")


@api_v1.route("/status", methods=["GET"])
def status():
    return jsonify({"status": "ok", "service": "EcoVolt API", "version": "1.0"})


@api_v1.route("/pickup-requests", methods=["POST"])
def create_pickup_request():
    payload = request.json or {}
    pickup = PickupService.create_pickup_request(payload)
    return jsonify({"pickup": pickup, "message": "Pickup request registered."}), 201


@api_v1.route("/rewards", methods=["GET"])
def rewards():
    rewards = RewardService.fetch_rewards()
    return jsonify({"rewards": rewards})


@api_v1.route("/reports", methods=["GET"])
def api_reports():
    metrics = ReportService.generate_system_metrics()
    return jsonify({"reports": metrics})


@api_v1.route("/notifications", methods=["GET"])
def api_notifications():
    items = NotificationService.fetch_system_notifications()
    return jsonify({"notifications": items})
