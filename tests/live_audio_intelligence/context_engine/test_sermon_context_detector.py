"""
Audio Copilot

I-105.4 — Context Engine
Tests: Sermon Context Detector
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.context_engine.sermon_context_detector import (
    SermonContextDetector,
)
from live_audio_intelligence.models.context import Context
from live_audio_intelligence.models.intent import Intent


def _intent(
    intent_type: str = "speech_activity",
    channel: int = 1,
    confidence: float = 0.80,
    timestamp: datetime | None = None,
) -> Intent:
    if timestamp is None:
        timestamp = datetime.now(UTC)

    return Intent(
        intent_type=intent_type,
        channel=channel,
        confidence=confidence,
        timestamp=timestamp,
    )


def test_create_sermon_context_detector():
    detector = SermonContextDetector()

    assert isinstance(detector, SermonContextDetector)


def test_detect_empty_list_returns_none():
    detector = SermonContextDetector()

    context = detector.detect(
        intents=[],
        probability=0.90,
    )

    assert context is None


def test_detect_returns_context():
    detector = SermonContextDetector()

    intents = [
        _intent(),
    ]

    context = detector.detect(
        intents=intents,
        probability=0.85,
    )

    assert isinstance(context, Context)


def test_detect_preserves_timestamp():
    detector = SermonContextDetector()

    timestamp = datetime.now(UTC)

    intents = [
        _intent(timestamp=timestamp),
    ]

    context = detector.detect(
        intents=intents,
        probability=0.91,
    )

    assert context.timestamp == timestamp


def test_detect_preserves_probability_as_confidence():
    detector = SermonContextDetector()

    intents = [
        _intent(),
    ]

    context = detector.detect(
        intents=intents,
        probability=0.73,
    )

    assert context.confidence == 0.73


def test_detect_sets_context_type():
    detector = SermonContextDetector()

    intents = [
        _intent(),
    ]

    context = detector.detect(
        intents=intents,
        probability=0.88,
    )

    assert context.context_type == "sermon"


def test_metadata_contains_source():
    detector = SermonContextDetector()

    intents = [
        _intent(),
    ]

    context = detector.detect(
        intents=intents,
        probability=0.95,
    )

    assert context.metadata["source"] == "SermonContextDetector"


def test_metadata_contains_intent_count():
    detector = SermonContextDetector()

    intents = [
        _intent(),
        _intent(),
        _intent(),
    ]

    context = detector.detect(
        intents=intents,
        probability=0.90,
    )

    assert context.metadata["intent_count"] == 3


def test_repr():
    detector = SermonContextDetector()

    assert repr(detector) == (
        "SermonContextDetector("
        "context_type='sermon')"
    )


