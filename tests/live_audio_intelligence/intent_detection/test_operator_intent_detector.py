"""
Audio Copilot

I-105.3 — Intent Detection
Tests: Operator Intent Detector
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.intent_detection.operator_intent_detector import (
    OperatorIntentDetector,
)
from live_audio_intelligence.models.evidence import Evidence
from live_audio_intelligence.models.intent import Intent


def _evidence(
    channel: int = 1,
    confidence: float = 0.80,
) -> Evidence:
    return Evidence(
        evidence_type="operator",
        channel=channel,
        value=0.75,
        confidence=confidence,
        timestamp=datetime.now(UTC),
        metadata={},
    )


def test_create_operator_intent_detector():
    detector = OperatorIntentDetector()

    assert isinstance(detector, OperatorIntentDetector)


def test_detect_empty_list_returns_none():
    detector = OperatorIntentDetector()

    intent = detector.detect(
        evidences=[],
        probability=0.90,
    )

    assert intent is None


def test_detect_returns_intent():
    detector = OperatorIntentDetector()

    evidences = [
        _evidence(),
    ]

    intent = detector.detect(
        evidences=evidences,
        probability=0.85,
    )

    assert isinstance(intent, Intent)


def test_detect_preserves_channel():
    detector = OperatorIntentDetector()

    evidences = [
        _evidence(channel=7),
    ]

    intent = detector.detect(
        evidences=evidences,
        probability=0.92,
    )

    assert intent.channel == 7


def test_detect_preserves_timestamp():
    detector = OperatorIntentDetector()

    timestamp = datetime.now(UTC)

    evidences = [
        Evidence(
            evidence_type="operator",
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
    detector = OperatorIntentDetector()

    evidences = [
        _evidence(),
    ]

    intent = detector.detect(
        evidences=evidences,
        probability=0.73,
    )

    assert intent.confidence == 0.73


def test_detect_sets_intent_type():
    detector = OperatorIntentDetector()

    evidences = [
        _evidence(),
    ]

    intent = detector.detect(
        evidences=evidences,
        probability=0.81,
    )

    assert intent.intent_type == "operator_activity"


def test_metadata_contains_source():
    detector = OperatorIntentDetector()

    evidences = [
        _evidence(),
    ]

    intent = detector.detect(
        evidences=evidences,
        probability=0.95,
    )

    assert (
        intent.metadata["source"]
        == "OperatorIntentDetector"
    )


def test_metadata_contains_evidence_count():
    detector = OperatorIntentDetector()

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
    detector = OperatorIntentDetector()

    assert (
        repr(detector)
        == (
            "OperatorIntentDetector("
            "intent_type='operator_activity')"
        )
    )


