"""
Audio Copilot

I-105.2 — Audio Analysis
Tests: Audio Analysis
"""

from __future__ import annotations

from live_audio_intelligence.audio_analysis.audio_analysis import (
    AudioAnalysis,
)
from live_audio_intelligence.models.audio_event import AudioEvent
from live_audio_intelligence.models.evidence import Evidence


def test_create_audio_analysis():
    analysis = AudioAnalysis()

    assert isinstance(analysis, AudioAnalysis)


def test_analyzers_are_created():
    analysis = AudioAnalysis()

    assert len(analysis.analyzers) == 12


def test_analyze_returns_list():
    analysis = AudioAnalysis()

    event = AudioEvent(
        event_type="voice",
        channel=1,
        intensity=0.80,
    )

    evidences = analysis.analyze(event)

    assert isinstance(evidences, list)


def test_analyze_returns_one_evidence_per_analyzer():
    analysis = AudioAnalysis()

    event = AudioEvent(
        event_type="voice",
        channel=2,
        intensity=0.55,
    )

    evidences = analysis.analyze(event)

    assert len(evidences) == len(analysis.analyzers)


def test_all_items_are_evidence():
    analysis = AudioAnalysis()

    event = AudioEvent(
        event_type="voice",
        channel=3,
        intensity=0.40,
    )

    evidences = analysis.analyze(event)

    assert all(
        isinstance(evidence, Evidence)
        for evidence in evidences
    )


def test_all_evidences_preserve_channel():
    analysis = AudioAnalysis()

    event = AudioEvent(
        event_type="voice",
        channel=7,
        intensity=0.65,
    )

    evidences = analysis.analyze(event)

    assert all(
        evidence.channel == event.channel
        for evidence in evidences
    )


def test_all_evidences_preserve_timestamp():
    analysis = AudioAnalysis()

    event = AudioEvent(
        event_type="voice",
        channel=4,
        intensity=0.91,
    )

    evidences = analysis.analyze(event)

    assert all(
        evidence.timestamp == event.timestamp
        for evidence in evidences
    )


def test_all_evidences_preserve_event_type():
    analysis = AudioAnalysis()

    event = AudioEvent(
        event_type="voice_activity",
        channel=6,
        intensity=0.72,
    )

    evidences = analysis.analyze(event)

    assert all(
        evidence.metadata["event_type"] == event.event_type
        for evidence in evidences
    )


def test_repr():
    analysis = AudioAnalysis()

    assert repr(analysis) == "AudioAnalysis(analyzers=12)"


