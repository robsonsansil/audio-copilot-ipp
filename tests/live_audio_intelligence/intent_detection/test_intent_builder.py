"""
Audio Copilot

I-105.3 — Intent Detection
Tests: Intent Builder
"""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from live_audio_intelligence.intent_detection.intent_builder import (
    IntentBuilder,
)
from live_audio_intelligence.models.evidence import Evidence
from live_audio_intelligence.models.intent import Intent


def _evidence(
    channel: int = 1,
    confidence: float = 0.80,
) -> Evidence:
    return Evidence(
        evidence_type="test",
        channel=channel,
        value=0.75,
        confidence=confidence,
        timestamp=datetime.now(UTC),
        metadata={},
    )


def test_create_intent_builder():
    builder = IntentBuilder()

    assert isinstance(builder, IntentBuilder)


def test_build_returns_intent():
    builder = IntentBuilder()

    intent = builder.build(
        intent_type="speech_activity",
        evidences=[_evidence()],
        confidence=0.91,
        source="SpeechIntentDetector",
    )

    assert isinstance(intent, Intent)


def test_build_preserves_intent_type():
    builder = IntentBuilder()

    intent = builder.build(
        intent_type="operator_activity",
        evidences=[_evidence()],
        confidence=0.85,
        source="OperatorIntentDetector",
    )

    assert intent.intent_type == "operator_activity"


def test_build_preserves_channel():
    builder = IntentBuilder()

    intent = builder.build(
        intent_type="speech_activity",
        evidences=[_evidence(channel=7)],
        confidence=0.80,
        source="SpeechIntentDetector",
    )

    assert intent.channel == 7


def test_build_preserves_confidence():
    builder = IntentBuilder()

    intent = builder.build(
        intent_type="speech_activity",
        evidences=[_evidence()],
        confidence=0.73,
        source="SpeechIntentDetector",
    )

    assert intent.confidence == 0.73


def test_build_preserves_timestamp():
    builder = IntentBuilder()

    timestamp = datetime.now(UTC)

    evidence = Evidence(
        evidence_type="test",
        channel=4,
        value=0.5,
        confidence=0.8,
        timestamp=timestamp,
        metadata={},
    )

    intent = builder.build(
        intent_type="speech_activity",
        evidences=[evidence],
        confidence=0.90,
        source="SpeechIntentDetector",
    )

    assert intent.timestamp == timestamp


def test_build_metadata_contains_source():
    builder = IntentBuilder()

    intent = builder.build(
        intent_type="speech_activity",
        evidences=[_evidence()],
        confidence=0.90,
        source="SpeechIntentDetector",
    )

    assert (
        intent.metadata["source"]
        == "SpeechIntentDetector"
    )


def test_build_metadata_contains_evidence_count():
    builder = IntentBuilder()

    intent = builder.build(
        intent_type="speech_activity",
        evidences=[
            _evidence(),
            _evidence(),
            _evidence(),
        ],
        confidence=0.90,
        source="SpeechIntentDetector",
    )

    assert intent.metadata["evidence_count"] == 3


def test_build_without_evidence_raises_value_error():
    builder = IntentBuilder()

    with pytest.raises(ValueError):
        builder.build(
            intent_type="speech_activity",
            evidences=[],
            confidence=0.90,
            source="SpeechIntentDetector",
        )


def test_repr():
    builder = IntentBuilder()

    assert repr(builder) == "IntentBuilder()"


