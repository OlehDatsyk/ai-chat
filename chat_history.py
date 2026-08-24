"""In-memory conversation history management.

This module keeps the storage interface intentionally simple and isolated
from the rest of the app (Open/Closed Principle). It could be swapped for a
Redis-backed or database-backed implementation later without touching
app.py or ai_service.py, as long as the public interface below is kept.
"""
from __future__ import annotations

import logging
import threading
from typing import Dict, List, TypedDict

logger = logging.getLogger(__name__)


class Message(TypedDict):
    """A single conversation turn."""

    role: str  # "user" | "assistant"
    content: str


class ChatHistory:
    """Thread-safe, in-memory store of per-session conversation history.

    Each session (browser tab / user) is identified by a session_id string
    (see app.py, which uses Flask's signed session cookie to generate one).
    History lives only in server memory and is cleared when the app
    restarts - perfectly fine for a demo/learning project. For production,
    replace this class with a persistent store (Redis, PostgreSQL, etc.)
    while keeping the same public methods so app.py needs no changes.
    """

    def __init__(self, max_messages: int = 20) -> None:
        """
        Args:
            max_messages: maximum number of messages kept per session.
                Older messages are dropped once this limit is exceeded,
                which also keeps token usage (and cost) bounded.
        """
        self._sessions: Dict[str, List[Message]] = {}
        self._lock = threading.Lock()
        self._max_messages = max_messages

    def add_message(self, session_id: str, role: str, content: str) -> None:
        """Append a message to a session's history, trimming old messages."""
        with self._lock:
            history = self._sessions.setdefault(session_id, [])
            history.append({"role": role, "content": content})
            overflow = len(history) - self._max_messages
            if overflow > 0:
                del history[:overflow]
            logger.debug("Session %s now has %d messages", session_id, len(history))

    def get_history(self, session_id: str) -> List[Message]:
        """Return a shallow copy of the conversation history for a session."""
        with self._lock:
            return list(self._sessions.get(session_id, []))

    def clear(self, session_id: str) -> None:
        """Remove all history for a session."""
        with self._lock:
            self._sessions.pop(session_id, None)
            logger.info("Cleared history for session %s", session_id)
