"""
Audio Copilot

I-105.3 — Intent Detection
Tests: Intent Detection
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.intent_detection.intent_detection import (
    IntentDetection,
)
from live_audio_intelligence.models.evidence import Evidence
from live_audio_intelligence.models.intent import Intent


def _evidence(
    channel: int = 1,
    confidence: float = 0.80,
) -> Evidence:
    return Evidence(
        evidence_type="speech_energy",
        channel=channel,
        value=0.75,
        confidence=confidence,
        timestamp=datetime.now(UTC),
        metadata={},
    )


def test_create_intent_detection():
    detector = IntentDetection()

    assert isinstance(detector, IntentDetection)


def test_detect_empty_list_returns_empty_list():
    detector = IntentDetection()

    intents = detector.detect([])

    assert intents == []


def test_detect_returns_list():
    detector = IntentDetection()

    intents = detector.detect([
        _evidence(),
    ])

    assert isinstance(intents, list)


def test_detect_returns_only_intent_objects():
    detector = IntentDetection()

    intents = detector.detect([
        _evidence(),
    ])

    assert len(intents) > 0

    assert all(
        isinstance(intent, Intent)
        for intent in intents
    )


def test_detect_generates_one_intent_per_detector():
    detector = IntentDetection()

    intents = detector.detect([
        _evidence(),
    ])

    assert len(intents) == 6


def test_detect_preserves_channel():
    detector = IntentDetection()

    intents = detector.detect([
        _evidence(channel=8),
    ])

    assert all(
        intent.channel == 8
        for intent in intents
    )


def test_detect_preserves_timestamp():
    detector = IntentDetection()

    timestamp = datetime.now(UTC)

    evidence = Evidence(
        evidence_type="speech_energy",
        channel=4,
        value=0.81,
        confidence=0.92,
        timestamp=timestamp,
        metadata={},
    )

    intents = detector.detect([evidence])

    assert all(
        intent.timestamp == timestamp
        for intent in intents
    )


def test_detect_confidence_between_zero_and_one():
    detector = IntentDetection()

    intents = detector.detect([
        _evidence(confidence=0.93),
    ])

    assert all(
        0.0 <= intent.confidence <= 1.0
        for intent in intents
    )


def test_detect_metadata_contains_source():
    detector = IntentDetection()

    intents = detector.detect([
        _evidence(),
    ])

    assert all(
        "source" in intent.metadata
        for intent in intents
    )


def test_detect_metadata_contains_evidence_count():
    detector = IntentDetection()

    intents = detector.detect([
        _evidence(),
        _evidence(),
        _evidence(),
    ])

    assert all(
        intent.metadata["evidence_count"] == 3
        for intent in intents
    )


def test_repr():
    detector = IntentDetection()

    assert repr(detector) == "IntentDetection()"


