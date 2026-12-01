from flask import Blueprint, current_app, jsonify, make_response, request, session
from chatbot_service import clear_chat_session, get_chat_history, process_chat_message, send_chat_message

chatbot_bp = Blueprint("chatbot", __name__)


def _apply_cors(response):
    origin = request.headers.get("Origin")
    if origin:
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Access-Control-Allow-Credentials"] = "true"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


def _resolve_db_path() -> str | None:
    cfg = current_app.config
    for key in ("DB_PATH", "DATABASE", "SQLITE_DB_PATH"):
        val = cfg.get(key)
        if val:
            return str(val)
    return None


@chatbot_bp.route("/api/chat", methods=["OPTIONS"])
@chatbot_bp.route("/chat", methods=["OPTIONS"])
def chat_options():
    return _apply_cors(make_response("", 204))


def _handle_chat_request():
    try:
        payload = request.get_json(silent=True)
        if payload is None and request.form:
            payload = request.form.to_dict()
        payload = payload or {}

        raw_msg = (
            payload.get("message")
            or payload.get("query")
            or payload.get("prompt")
            or ""
        )
        message = str(raw_msg).strip()
        if not message:
            resp = make_response(
                jsonify({
                    "error": "Empty message received. Please type a scheme name or question.",
                    "reply": "Please enter a scheme name or question."
                }),
                400,
            )
            return _apply_cors(resp)

        db_path = _resolve_db_path()
        reply = send_chat_message(message=message, session_state=session, db_path=db_path)
        resp = make_response(jsonify({"reply": reply, "response": reply, "status": "ok"}), 200)
        return _apply_cors(resp)

    except Exception as exc:
        current_app.logger.exception("Error in /api/chat: %s", exc)
        resp = make_response(
            jsonify({
                "error": f"Backend chat error ({type(exc).__name__}): {exc}",
                "reply": f"Server error while processing request: {exc}"
            }),
            500,
        )
        return _apply_cors(resp)


@chatbot_bp.route("/api/chat", methods=["POST"])
def api_chat():
    return _handle_chat_request()


@chatbot_bp.route("/chat", methods=["POST"])
def chat_post():
    return _handle_chat_request()


@chatbot_bp.route("/api/chat/history", methods=["GET"])
def api_chat_history():
    return _apply_cors(make_response(jsonify({"history": get_chat_history(session)}), 200))


@chatbot_bp.route("/api/chat/clear", methods=["POST"])
def api_chat_clear():
    clear_chat_session(session)
    return _apply_cors(make_response(jsonify({"status": "cleared"}), 200))