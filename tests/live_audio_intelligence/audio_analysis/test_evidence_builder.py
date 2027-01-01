"""
Audio Copilot

I-105.2 — Audio Analysis
Tests: Evidence Builder
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.audio_analysis.evidence_builder import (
    EvidenceBuilder,
)
from live_audio_intelligence.models.audio_event import AudioEvent
from live_audio_intelligence.models.evidence import Evidence


def test_create_evidence_builder():
    builder = EvidenceBuilder()

    assert isinstance(builder, EvidenceBuilder)


def test_build_returns_evidence():
    builder = EvidenceBuilder()

    event = AudioEvent(
        event_type="rms_growth",
        channel=5,
        intensity=0.82,
    )

    evidence = builder.build(
        event=event,
        evidence_type="rms",
    )

    assert isinstance(evidence, Evidence)


def test_build_preserves_channel():
    builder = EvidenceBuilder()

    event = AudioEvent(
        event_type="rms_growth",
        channel=12,
        intensity=0.45,
    )

    evidence = builder.build(
        event=event,
        evidence_type="rms",
    )

    assert evidence.channel == event.channel


def test_build_preserves_intensity_as_value():
    builder = EvidenceBuilder()

    event = AudioEvent(
        event_type="rms_growth",
        channel=3,
        intensity=0.91,
    )

    evidence = builder.build(
        event=event,
        evidence_type="rms",
    )

    assert evidence.value == event.intensity


def test_build_preserves_timestamp():
    builder = EvidenceBuilder()

    timestamp = datetime.now(UTC)

    event = AudioEvent(
        event_type="rms_growth",
        channel=1,
        intensity=0.70,
        timestamp=timestamp,
    )

    evidence = builder.build(
        event=event,
        evidence_type="rms",
    )

    assert evidence.timestamp == timestamp


def test_build_preserves_confidence():
    builder = EvidenceBuilder()

    event = AudioEvent(
        event_type="rms_growth",
        channel=8,
        intensity=0.33,
    )

    evidence = builder.build(
        event=event,
        evidence_type="rms",
        confidence=0.87,
    )

    assert evidence.confidence == 0.87


def test_metadata_contains_source():
    builder = EvidenceBuilder()

    event = AudioEvent(
        event_type="rms_growth",
        channel=9,
        intensity=0.52,
    )

    evidence = builder.build(
        event=event,
        evidence_type="rms",
    )

    assert evidence.metadata["source"] == "EvidenceBuilder"


def test_metadata_contains_original_event_type():
    builder = EvidenceBuilder()

    event = AudioEvent(
        event_type="rms_growth",
        channel=9,
        intensity=0.52,
    )

    evidence = builder.build(
        event=event,
        evidence_type="rms",
    )

    assert evidence.metadata["event_type"] == event.event_type


def test_build_preserves_evidence_type():
    builder = EvidenceBuilder()

    event = AudioEvent(
        event_type="spectrum_peak",
        channel=2,
        intensity=0.40,
    )

    evidence = builder.build(
        event=event,
        evidence_type="spectrum",
    )

    assert evidence.evidence_type == "spectrum"


def test_repr():
    builder = EvidenceBuilder()

    assert repr(builder) == "EvidenceBuilder()"


