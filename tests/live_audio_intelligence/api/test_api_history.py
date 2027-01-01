from __future__ import annotations

from dataclasses import FrozenInstanceError
from datetime import datetime

import pytest

from src.live_audio_intelligence.api.api_history import APIHistory


def test_default_history():
    history = APIHistory()

    assert isinstance(history.timestamp, datetime)
    assert history.operation == ""
    assert history.success is True
    assert history.message == ""
    assert history.details == {}


def test_custom_history():
    timestamp = datetime(2026, 12, 20, 10, 30, 0)

    history = APIHistory(
        timestamp=timestamp,
        operation="assist",
        success=False,
        message="Recommendation rejected.",
        details={
            "channel": 5,
            "confidence": 0.82,
        },
    )

    assert history.timestamp == timestamp
    assert history.operation == "assist"
    assert history.success is False
    assert history.message == "Recommendation rejected."
    assert history.details == {
        "channel": 5,
        "confidence": 0.82,
    }


def test_is_success():
    history = APIHistory(success=True)

    assert history.is_success() is True

    history = APIHistory(success=False)

    assert history.is_success() is False


def test_has_message():
    history = APIHistory(message="Smart Gain executed.")

    assert history.has_message() is True

    history = APIHistory()

    assert history.has_message() is False


def test_has_details():
    history = APIHistory(details={"channel": 7})

    assert history.has_details() is True

    history = APIHistory()

    assert history.has_details() is False


def test_history_is_immutable():
    history = APIHistory()

    with pytest.raises(FrozenInstanceError):
        history.operation = "predict"


