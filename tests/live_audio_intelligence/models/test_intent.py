"""
Audio Copilot

I-105.1 — Live Audio Intelligence
Tests: Intent Model
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.models.intent import Intent


def test_create_intent():
    intent = Intent(
        intent_type="speech_activity",
        channel=3,
    )

    assert isinstance(intent, Intent)


def test_preserves_intent_type():
    intent = Intent(
        intent_type="vocal_activity",
        channel=5,
    )

    assert intent.intent_type == "vocal_activity"


def test_preserves_channel():
    intent = Intent(
        intent_type="operator_activity",
        channel=12,
    )

    assert intent.channel == 12


def test_default_confidence():
    intent = Intent(
        intent_type="feedback_activity",
        channel=1,
    )

    assert intent.confidence == 0.0


def test_preserves_confidence():
    intent = Intent(
        intent_type="speech_activity",
        channel=2,
        confidence=0.87,
    )

    assert intent.confidence == 0.87


def test_default_timestamp():
    before = datetime.now(UTC)

    intent = Intent(
        intent_type="speech_activity",
        channel=4,
    )

    after = datetime.now(UTC)

    assert before <= intent.timestamp <= after


def test_preserves_timestamp():
    timestamp = datetime.now(UTC)

    intent = Intent(
        intent_type="vocal_activity",
        channel=6,
        timestamp=timestamp,
    )

    assert intent.timestamp == timestamp


def test_default_metadata():
    intent = Intent(
        intent_type="speech_activity",
        channel=1,
    )

    assert intent.metadata == {}


def test_preserves_metadata():
    metadata = {
        "source": "SpeechIntentDetector",
        "probability": 0.93,
    }

    intent = Intent(
        intent_type="speech_activity",
        channel=8,
        metadata=metadata,
    )

    assert intent.metadata == metadata


def test_repr():
    intent = Intent(
        intent_type="speech_activity",
        channel=7,
        confidence=0.91,
    )

    assert repr(intent) == (
        "Intent("
        "intent_type='speech_activity', "
        "channel=7, "
        "confidence=0.91)"
    )


