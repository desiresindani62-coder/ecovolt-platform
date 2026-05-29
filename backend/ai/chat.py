from flask import Blueprint, jsonify, request

ai_bp = Blueprint("ai", __name__, url_prefix="/ai")


@ai_bp.route("/chat", methods=["POST"])
def chat():
    payload = request.json or {}
    user_prompt = payload.get("message", "")

    # Placeholder AI chat response. Replace with your AI provider integration.
    response_message = (
        "EcoVolt AI Assistant online. "
        "Ask about recycling workflows, pickup status, rewards, or sustainability insights."
    )
    return jsonify({"query": user_prompt, "response": response_message})
