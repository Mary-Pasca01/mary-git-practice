"""
DAY 25 - CI VALIDATION TESTS

Purpose:
    Validate basic application behavior
    without calling Ollama.

Run:
    python -m pytest -v Day25/test_ci_validation.py
"""

import sys

from pathlib import Path

import pytest


# Add Day24 to Python import path.

ROOT_DIR = Path(__file__).resolve().parents[1]

DAY24_DIR = ROOT_DIR / "Day24"

sys.path.insert(
    0,
    str(DAY24_DIR)
)


from app.config import get_settings  # noqa: E402
from app.agent import FALLBACK_MESSAGE  # noqa: E402


# ============================================================
# TEST 1 - APPLICATION CONFIGURATION
# ============================================================

def test_model_configuration():

    settings = get_settings()

    assert settings.ollama_model

    assert isinstance(
        settings.ollama_model,
        str
    )


# ============================================================
# TEST 2 - APPLICATION PORT
# ============================================================

def test_application_port():

    settings = get_settings()

    assert 1 <= settings.app_port <= 65535


# ============================================================
# TEST 3 - RETRY CONFIGURATION
# ============================================================

def test_retry_configuration():

    settings = get_settings()

    assert settings.max_attempts >= 1


# ============================================================
# TEST 4 - TIMEOUT CONFIGURATION
# ============================================================

def test_timeout_configuration():

    settings = get_settings()

    assert settings.request_timeout > 0


# ============================================================
# TEST 5 - FALLBACK RESPONSE
# ============================================================

def test_fallback_message():

    assert FALLBACK_MESSAGE

    assert isinstance(
        FALLBACK_MESSAGE,
        str
    )


# ============================================================
# TEST 6 - ENVIRONMENT OVERRIDE
# ============================================================

def test_environment_override(monkeypatch):

    monkeypatch.setenv(
        "OLLAMA_MODEL",
        "test-model"
    )

    settings = get_settings()

    assert settings.ollama_model == "test-model"


# ============================================================
# TEST 7 - INVALID CONFIGURATION DETECTION
# ============================================================

def test_invalid_port_configuration(monkeypatch):

    monkeypatch.setenv(
        "APP_PORT",
        "invalid"
    )

    with pytest.raises(ValueError):

        get_settings()