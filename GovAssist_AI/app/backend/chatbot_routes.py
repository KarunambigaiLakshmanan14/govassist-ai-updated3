from flask import Blueprint, jsonify, request, session
from chatbot_service import (
    clear_chat_session,
    get_chat_history,
    process_chat_message,
)

chatbot_bp = Blueprint("chatbot", __name__)


def _require_authenticated_user():
    """Ensure only authenticated portal sessions can access chatbot APIs."""
    if "user_id" not in session:
        return jsonify({
            "status": "error",
            "error": "Please sign in to your Citizen Portal account to use the AI Assistant."
        }), 401
    return None


@chatbot_bp.route("/api/chatbot/history", methods=["GET"])
def chatbot_history():
    auth_error = _require_authenticated_user()
    if auth_error:
        return auth_error

    data = get_chat_history(session)
    return jsonify({
        "status": "ok",
        "user_name": session.get("user_name") or "Citizen",
        **data,
    })


@chatbot_bp.route("/api/chatbot/message", methods=["POST"])
def chatbot_message():
    auth_error = _require_authenticated_user()
    if auth_error:
        return auth_error

    if not request.is_json:
        return jsonify({
            "status": "error",
            "error": "Invalid request format. Please send a JSON payload."
        }), 400

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({
            "status": "error",
            "error": "Invalid JSON body."
        }), 400

    raw_message = payload.get("message")
    preferred_lang = payload.get("language", "auto")

    try:
        result = process_chat_message(session, raw_message, preferred_lang=preferred_lang)
        return jsonify(result), 200
    except ValueError as exc:
        return jsonify({
            "status": "error",
            "error": str(exc)
        }), 400
    except Exception:
        return jsonify({
            "status": "error",
            "error": "Unable to process your request right now. Please try again in a moment."
        }), 500


@chatbot_bp.route("/api/chatbot/clear", methods=["POST"])
def chatbot_clear():
    auth_error = _require_authenticated_user()
    if auth_error:
        return auth_error

    clear_chat_session(session)
    return jsonify({
        "status": "ok",
        "message": "Conversation cleared."
    }), 200
