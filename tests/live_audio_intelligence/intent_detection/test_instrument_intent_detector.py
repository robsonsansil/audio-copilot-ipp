"""
Audio Copilot

I-105.3 — Intent Detection
Tests: Instrument Intent Detector
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.intent_detection.instrument_intent_detector import (
    InstrumentIntentDetector,
)
from live_audio_intelligence.models.evidence import Evidence
from live_audio_intelligence.models.intent import Intent


def _evidence(
    channel: int = 1,
    confidence: float = 0.80,
) -> Evidence:
    return Evidence(
        evidence_type="instrument",
        channel=channel,
        value=0.75,
        confidence=confidence,
        timestamp=datetime.now(UTC),
        metadata={},
    )


def test_create_instrument_intent_detector():
    detector = InstrumentIntentDetector()

    assert isinstance(detector, InstrumentIntentDetector)


def test_detect_empty_list_returns_none():
    detector = InstrumentIntentDetector()

    intent = detector.detect(
        evidences=[],
        probability=0.90,
    )

    assert intent is None


def test_detect_returns_intent():
    detector = InstrumentIntentDetector()

    evidences = [
        _evidence(),
    ]

    intent = detector.detect(
        evidences=evidences,
        probability=0.85,
    )

    assert isinstance(intent, Intent)


def test_detect_preserves_channel():
    detector = InstrumentIntentDetector()

    evidences = [
        _evidence(channel=7),
    ]

    intent = detector.detect(
        evidences=evidences,
        probability=0.92,
    )

    assert intent.channel == 7


def test_detect_preserves_timestamp():
    detector = InstrumentIntentDetector()

    timestamp = datetime.now(UTC)

    evidences = [
        Evidence(
            evidence_type="instrument",
            channel=3,
            value=0.60,
            confidence=0.80,
            timestamp=timestamp,
            metadata={},
        )
    ]

    intent = detector.detect(
        evidences=evidences,
        probability=0.88,
    )

    assert intent.timestamp == timestamp


def test_detect_preserves_probability_as_confidence():
    detector = InstrumentIntentDetector()

    evidences = [
        _evidence(),
    ]

    intent = detector.detect(
        evidences=evidences,
        probability=0.73,
    )

    assert intent.confidence == 0.73


def test_detect_sets_intent_type():
    detector = InstrumentIntentDetector()

    evidences = [
        _evidence(),
    ]

    intent = detector.detect(
        evidences=evidences,
        probability=0.81,
    )

    assert intent.intent_type == "instrument_activity"


def test_metadata_contains_source():
    detector = InstrumentIntentDetector()

    evidences = [
        _evidence(),
    ]

    intent = detector.detect(
        evidences=evidences,
        probability=0.95,
    )

    assert (
        intent.metadata["source"]
        == "InstrumentIntentDetector"
    )


def test_metadata_contains_evidence_count():
    detector = InstrumentIntentDetector()

    evidences = [
        _evidence(),
        _evidence(),
        _evidence(),
    ]

    intent = detector.detect(
        evidences=evidences,
        probability=0.91,
    )

    assert intent.metadata["evidence_count"] == 3


def test_repr():
    detector = InstrumentIntentDetector()

    assert (
        repr(detector)
        == (
            "InstrumentIntentDetector("
            "intent_type='instrument_activity')"
        )
    )


