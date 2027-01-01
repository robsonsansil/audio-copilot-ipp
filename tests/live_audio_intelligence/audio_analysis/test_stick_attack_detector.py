"""
Audio Copilot

I-105.2 — Audio Analysis
Tests: Stick Attack Detector
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.audio_analysis.stick_attack_detector import (
    StickAttackDetector,
)
from live_audio_intelligence.models.audio_event import AudioEvent
from live_audio_intelligence.models.evidence import Evidence


def test_create_stick_attack_detector():
    detector = StickAttackDetector()

    assert isinstance(detector, StickAttackDetector)


def test_analyze_returns_evidence():
    detector = StickAttackDetector()

    event = AudioEvent(
        event_type="drum_hit",
        channel=5,
        intensity=0.82,
    )

    evidence = detector.analyze(event)

    assert isinstance(evidence, Evidence)


def test_analyze_preserves_channel():
    detector = StickAttackDetector()

    event = AudioEvent(
        event_type="drum_hit",
        channel=12,
        intensity=0.45,
    )

    evidence = detector.analyze(event)

    assert evidence.channel == event.channel


def test_analyze_preserves_intensity_as_value():
    detector = StickAttackDetector()

    event = AudioEvent(
        event_type="drum_hit",
        channel=3,
        intensity=0.91,
    )

    evidence = detector.analyze(event)

    assert evidence.value == event.intensity


def test_analyze_preserves_timestamp():
    detector = StickAttackDetector()

    timestamp = datetime.now(UTC)

    event = AudioEvent(
        event_type="drum_hit",
        channel=1,
        intensity=0.70,
        timestamp=timestamp,
    )

    evidence = detector.analyze(event)

    assert evidence.timestamp == timestamp


def test_analyze_sets_confidence_to_one():
    detector = StickAttackDetector()

    event = AudioEvent(
        event_type="drum_hit",
        channel=8,
        intensity=0.33,
    )

    evidence = detector.analyze(event)

    assert evidence.confidence == 1.0


def test_metadata_contains_source():
    detector = StickAttackDetector()

    event = AudioEvent(
        event_type="drum_hit",
        channel=9,
        intensity=0.52,
    )

    evidence = detector.analyze(event)

    assert evidence.metadata["source"] == "StickAttackDetector"


def test_metadata_contains_original_event_type():
    detector = StickAttackDetector()

    event = AudioEvent(
        event_type="drum_hit",
        channel=9,
        intensity=0.52,
    )

    evidence = detector.analyze(event)

    assert evidence.metadata["event_type"] == event.event_type


def test_evidence_type_is_stick_attack():
    detector = StickAttackDetector()

    event = AudioEvent(
        event_type="drum_hit",
        channel=2,
        intensity=0.40,
    )

    evidence = detector.analyze(event)

    assert evidence.evidence_type == "stick_attack"


def test_repr():
    detector = StickAttackDetector()

    assert repr(detector) == "StickAttackDetector()"


