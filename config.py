"""Configuration module for the AI Chat application.

Loads and validates all configuration values from environment variables.
Centralizing configuration here follows the Single Responsibility Principle
and keeps the rest of the application environment-agnostic. No secret is
ever hardcoded - everything comes from the process environment / .env file.
"""
from __future__ import annotations

import logging
import os
from dataclasses import dataclass

from dotenv import load_dotenv

# Load variables from a .env file (if present) into the process environment.
# This is safe to call even if no .env file exists.
load_dotenv()

logger = logging.getLogger(__name__)

DEFAULT_SYSTEM_PROMPT = (
    "You are a helpful, friendly, and knowledgeable AI assistant. "
    "Answer clearly and concisely, and use Markdown formatting "
    "(including fenced code blocks with language hints) when it "
    "improves readability."
)


class ConfigError(Exception):
    """Raised when required configuration is missing or invalid."""


def _get_bool(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _get_float(name: str, default: float) -> float:
    value = os.getenv(name)
    if value is None or value.strip() == "":
        return default
    try:
        return float(value)
    except ValueError:
        logger.warning("Invalid float for %s=%r, using default %.2f", name, value, default)
        return default


def _get_int(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None or value.strip() == "":
        return default
    try:
        return int(value)
    except ValueError:
        logger.warning("Invalid int for %s=%r, using default %d", name, value, default)
        return default


@dataclass(frozen=True)
class Config:
    """Immutable application configuration.

    Instances should be created via Config.load(), never constructed
    directly with hardcoded values.
    """

    OPENAI_API_KEY: str
    OPENAI_MODEL: str = "gpt-4o-mini"
    TEMPERATURE: float = 0.7
    MAX_OUTPUT_TOKENS: int = 1024
    SYSTEM_PROMPT: str = DEFAULT_SYSTEM_PROMPT
    FLASK_SECRET_KEY: str = "dev-secret-key-change-me"
    FLASK_DEBUG: bool = False
    FLASK_HOST: str = "127.0.0.1"
    FLASK_PORT: int = 8000
    MAX_HISTORY_MESSAGES: int = 20

    @staticmethod
    def load() -> "Config":
        """Build a Config instance from environment variables.

        Raises:
            ConfigError: if a required variable (OPENAI_API_KEY) is missing.
        """
        api_key = os.getenv("OPENAI_API_KEY", "").strip()
        if not api_key:
            raise ConfigError(
                "OPENAI_API_KEY is not set. Copy .env.example to .env and add "
                "your OpenAI API key before running the application. "
                "See the README.md 'Getting an OpenAI API key' section."
            )

        return Config(
            OPENAI_API_KEY=api_key,
            OPENAI_MODEL=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            TEMPERATURE=_get_float("OPENAI_TEMPERATURE", 0.7),
            MAX_OUTPUT_TOKENS=_get_int("OPENAI_MAX_OUTPUT_TOKENS", 1024),
            SYSTEM_PROMPT=os.getenv("SYSTEM_PROMPT", DEFAULT_SYSTEM_PROMPT),
            FLASK_SECRET_KEY=os.getenv("FLASK_SECRET_KEY", "dev-secret-key-change-me"),
            FLASK_DEBUG=_get_bool("FLASK_DEBUG", False),
            FLASK_HOST=os.getenv("FLASK_HOST", "127.0.0.1"),
            FLASK_PORT=_get_int("FLASK_PORT", 8000),
            MAX_HISTORY_MESSAGES=_get_int("MAX_HISTORY_MESSAGES", 20),
        )
