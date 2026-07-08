"""Flask application entry point for the AI Chat app.

Run with:
    python app.py

This module wires together config, chat_history, and ai_service into a
small set of HTTP routes. It contains no OpenAI-specific code — that logic
lives entirely in ai_service.py — which keeps this file focused purely on
HTTP concerns (routing, request/response handling, sessions).
"""
from __future__ import annotations

import json
import logging
import uuid
from typing import Iterator

from flask import Flask, Response, render_template, request, session, stream_with_context

from ai_service import AIService, AIServiceError
from chat_history import ChatHistory
from config import Config, ConfigError

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


def create_app(config: Config | None = None) -> Flask:
    """Application factory.

    Using a factory (rather than module-level globals) makes the app easy
    to configure differently for tests vs. production, and avoids import-time
    side effects.
    """
    if config is None:
        try:
            config = Config.load()
        except ConfigError as exc:
            logger.error(str(exc))
            raise

    app = Flask(__name__)
    app.secret_key = config.FLASK_SECRET_KEY

    ai_service = AIService(config)
    chat_history = ChatHistory(max_messages=config.MAX_HISTORY_MESSAGES)

    def _get_session_id() -> str:
        """Return a stable per-browser session id, creating one if needed."""
        if "session_id" not in session:
            session["session_id"] = str(uuid.uuid4())
        return session["session_id"]

    def _json_response(payload: dict, status: int = 200) -> Response:
        return Response(json.dumps(payload), status=status, mimetype="application/json")

    @app.route("/")
    def index() -> str:
        _get_session_id()
        return render_template(
            "index.html",
            model=config.OPENAI_MODEL,
            temperature=config.TEMPERATURE,
        )

    @app.route("/api/chat", methods=["POST"])
    def chat() -> Response:
        """Accept a user message and stream back the assistant's reply as
        Server-Sent-Events-style chunks (``data: {...}\\n\\n``).
        """
        data = request.get_json(silent=True) or {}
        user_message = (data.get("message") or "").strip()

        if not user_message:
            return _json_response({"error": "Message cannot be empty."}, status=400)

        if len(user_message) > 8000:
            return _json_response(
                {"error": "Message is too long (max 8000 characters)."}, status=400
            )

        # Temperature is demonstrated as a configurable, per-request parameter.
        try:
            temperature = float(data.get("temperature", config.TEMPERATURE))
        except (TypeError, ValueError):
            temperature = config.TEMPERATURE
        temperature = max(0.0, min(2.0, temperature))

        session_id = _get_session_id()
        history = chat_history.get_history(session_id)

        def generate() -> Iterator[str]:
            full_reply = ""
            try:
                for chunk in ai_service.stream_reply(
                    history=history,
                    user_message=user_message,
                    temperature=temperature,
                ):
                    full_reply += chunk
                    yield f"data: {json.dumps({'delta': chunk})}\n\n"

                # Persist the turn only after a full, successful response so
                # a failed/partial generation never pollutes memory.
                chat_history.add_message(session_id, "user", user_message)
                chat_history.add_message(session_id, "assistant", full_reply)
                yield f"data: {json.dumps({'done': True})}\n\n"
            except AIServiceError as exc:
                logger.error("AI service error: %s", exc)
                yield f"data: {json.dumps({'error': str(exc)})}\n\n"
            except Exception:  # noqa: BLE001
                logger.exception("Unhandled error during streaming")
                yield (
                    "data: "
                    + json.dumps({"error": "An unexpected server error occurred."})
                    + "\n\n"
                )

        return Response(
            stream_with_context(generate()),
            mimetype="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "X-Accel-Buffering": "no",  # disable proxy buffering (e.g. nginx)
                "Connection": "keep-alive",
            },
        )

    @app.route("/api/clear", methods=["POST"])
    def clear() -> Response:
        session_id = _get_session_id()
        chat_history.clear(session_id)
        return _json_response({"status": "cleared"})

    @app.route("/api/history", methods=["GET"])
    def get_history() -> Response:
        session_id = _get_session_id()
        return _json_response({"history": chat_history.get_history(session_id)})

    @app.route("/api/health", methods=["GET"])
    def health() -> Response:
        return _json_response({"status": "ok", "model": config.OPENAI_MODEL})

    @app.errorhandler(404)
    def not_found(_error):
        return _json_response({"error": "Not found"}, status=404)

    @app.errorhandler(500)
    def server_error(_error):
        logger.exception("Internal server error")
        return _json_response({"error": "Internal server error"}, status=500)

    return app


app = create_app()


if __name__ == "__main__":
    cfg = Config.load()
    logger.info("Starting AI Chat on http://%s:%s", cfg.FLASK_HOST, cfg.FLASK_PORT)
    app.run(host=cfg.FLASK_HOST, port=cfg.FLASK_PORT, debug=cfg.FLASK_DEBUG)
