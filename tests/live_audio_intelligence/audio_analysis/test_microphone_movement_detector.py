"""
Audio Copilot

I-105.2 — Audio Analysis
Tests: Microphone Movement Detector
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.audio_analysis.microphone_movement_detector import (
    MicrophoneMovementDetector,
)
from live_audio_intelligence.models.audio_event import AudioEvent
from live_audio_intelligence.models.evidence import Evidence


def test_create_microphone_movement_detector():
    detector = MicrophoneMovementDetector()

    assert isinstance(detector, MicrophoneMovementDetector)


def test_analyze_returns_evidence():
    detector = MicrophoneMovementDetector()

    event = AudioEvent(
        event_type="microphone_activity",
        channel=5,
        intensity=0.82,
    )

    evidence = detector.analyze(event)

    assert isinstance(evidence, Evidence)


def test_analyze_preserves_channel():
    detector = MicrophoneMovementDetector()

    event = AudioEvent(
        event_type="microphone_activity",
        channel=12,
        intensity=0.45,
    )

    evidence = detector.analyze(event)

    assert evidence.channel == event.channel


def test_analyze_preserves_intensity_as_value():
    detector = MicrophoneMovementDetector()

    event = AudioEvent(
        event_type="microphone_activity",
        channel=3,
        intensity=0.91,
    )

    evidence = detector.analyze(event)

    assert evidence.value == event.intensity


def test_analyze_preserves_timestamp():
    detector = MicrophoneMovementDetector()

    timestamp = datetime.now(UTC)

    event = AudioEvent(
        event_type="microphone_activity",
        channel=1,
        intensity=0.70,
        timestamp=timestamp,
    )

    evidence = detector.analyze(event)

    assert evidence.timestamp == timestamp


def test_analyze_sets_confidence_to_one():
    detector = MicrophoneMovementDetector()

    event = AudioEvent(
        event_type="microphone_activity",
        channel=8,
        intensity=0.33,
    )

    evidence = detector.analyze(event)

    assert evidence.confidence == 1.0


def test_metadata_contains_source():
    detector = MicrophoneMovementDetector()

    event = AudioEvent(
        event_type="microphone_activity",
        channel=9,
        intensity=0.52,
    )

    evidence = detector.analyze(event)

    assert evidence.metadata["source"] == "MicrophoneMovementDetector"


def test_metadata_contains_original_event_type():
    detector = MicrophoneMovementDetector()

    event = AudioEvent(
        event_type="microphone_activity",
        channel=9,
        intensity=0.52,
    )

    evidence = detector.analyze(event)

    assert evidence.metadata["event_type"] == event.event_type


def test_evidence_type_is_microphone_movement():
    detector = MicrophoneMovementDetector()

    event = AudioEvent(
        event_type="microphone_activity",
        channel=2,
        intensity=0.40,
    )

    evidence = detector.analyze(event)

    assert evidence.evidence_type == "microphone_movement"


def test_repr():
    detector = MicrophoneMovementDetector()

    assert repr(detector) == "MicrophoneMovementDetector()"


