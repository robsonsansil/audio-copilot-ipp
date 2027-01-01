"""
Audio Copilot

I-105.2 — Audio Analysis
Tests: Silence Detector
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.audio_analysis.silence_detector import (
    SilenceDetector,
)
from live_audio_intelligence.models.audio_event import AudioEvent
from live_audio_intelligence.models.evidence import Evidence


def test_create_silence_detector():
    detector = SilenceDetector()

    assert isinstance(detector, SilenceDetector)


def test_analyze_returns_evidence():
    detector = SilenceDetector()

    event = AudioEvent(
        event_type="low_signal",
        channel=5,
        intensity=0.00,
    )

    evidence = detector.analyze(event)

    assert isinstance(evidence, Evidence)


def test_analyze_preserves_channel():
    detector = SilenceDetector()

    event = AudioEvent(
        event_type="low_signal",
        channel=12,
        intensity=0.00,
    )

    evidence = detector.analyze(event)

    assert evidence.channel == event.channel


def test_analyze_preserves_intensity_as_value():
    detector = SilenceDetector()

    event = AudioEvent(
        event_type="low_signal",
        channel=3,
        intensity=0.00,
    )

    evidence = detector.analyze(event)

    assert evidence.value == event.intensity


def test_analyze_preserves_timestamp():
    detector = SilenceDetector()

    timestamp = datetime.now(UTC)

    event = AudioEvent(
        event_type="low_signal",
        channel=1,
        intensity=0.00,
        timestamp=timestamp,
    )

    evidence = detector.analyze(event)

    assert evidence.timestamp == timestamp


def test_analyze_sets_confidence_to_one():
    detector = SilenceDetector()

    event = AudioEvent(
        event_type="low_signal",
        channel=8,
        intensity=0.00,
    )

    evidence = detector.analyze(event)

    assert evidence.confidence == 1.0


def test_metadata_contains_source():
    detector = SilenceDetector()

    event = AudioEvent(
        event_type="low_signal",
        channel=9,
        intensity=0.00,
    )

    evidence = detector.analyze(event)

    assert evidence.metadata["source"] == "SilenceDetector"


def test_metadata_contains_original_event_type():
    detector = SilenceDetector()

    event = AudioEvent(
        event_type="low_signal",
        channel=9,
        intensity=0.00,
    )

    evidence = detector.analyze(event)

    assert evidence.metadata["event_type"] == event.event_type


def test_evidence_type_is_silence():
    detector = SilenceDetector()

    event = AudioEvent(
        event_type="low_signal",
        channel=2,
        intensity=0.00,
    )

    evidence = detector.analyze(event)

    assert evidence.evidence_type == "silence"


def test_repr():
    detector = SilenceDetector()

    assert repr(detector) == "SilenceDetector()"


