"""
Audio Copilot

I-105.2 — Audio Analysis
Tests: Spectrum Analyzer
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.audio_analysis.spectrum_analyzer import (
    SpectrumAnalyzer,
)
from live_audio_intelligence.models.audio_event import AudioEvent
from live_audio_intelligence.models.evidence import Evidence


def test_create_spectrum_analyzer():
    analyzer = SpectrumAnalyzer()

    assert isinstance(analyzer, SpectrumAnalyzer)


def test_analyze_returns_evidence():
    analyzer = SpectrumAnalyzer()

    event = AudioEvent(
        event_type="spectral_change",
        channel=5,
        intensity=0.82,
    )

    evidence = analyzer.analyze(event)

    assert isinstance(evidence, Evidence)


def test_analyze_preserves_channel():
    analyzer = SpectrumAnalyzer()

    event = AudioEvent(
        event_type="spectral_change",
        channel=12,
        intensity=0.45,
    )

    evidence = analyzer.analyze(event)

    assert evidence.channel == event.channel


def test_analyze_preserves_intensity_as_value():
    analyzer = SpectrumAnalyzer()

    event = AudioEvent(
        event_type="spectral_change",
        channel=3,
        intensity=0.91,
    )

    evidence = analyzer.analyze(event)

    assert evidence.value == event.intensity


def test_analyze_preserves_timestamp():
    analyzer = SpectrumAnalyzer()

    timestamp = datetime.now(UTC)

    event = AudioEvent(
        event_type="spectral_change",
        channel=1,
        intensity=0.70,
        timestamp=timestamp,
    )

    evidence = analyzer.analyze(event)

    assert evidence.timestamp == timestamp


def test_analyze_sets_confidence_to_one():
    analyzer = SpectrumAnalyzer()

    event = AudioEvent(
        event_type="spectral_change",
        channel=8,
        intensity=0.33,
    )

    evidence = analyzer.analyze(event)

    assert evidence.confidence == 1.0


def test_metadata_contains_source():
    analyzer = SpectrumAnalyzer()

    event = AudioEvent(
        event_type="spectral_change",
        channel=9,
        intensity=0.52,
    )

    evidence = analyzer.analyze(event)

    assert evidence.metadata["source"] == "SpectrumAnalyzer"


def test_metadata_contains_original_event_type():
    analyzer = SpectrumAnalyzer()

    event = AudioEvent(
        event_type="spectral_change",
        channel=9,
        intensity=0.52,
    )

    evidence = analyzer.analyze(event)

    assert evidence.metadata["event_type"] == event.event_type


def test_evidence_type_is_spectrum():
    analyzer = SpectrumAnalyzer()

    event = AudioEvent(
        event_type="spectral_change",
        channel=2,
        intensity=0.40,
    )

    evidence = analyzer.analyze(event)

    assert evidence.evidence_type == "spectrum"


def test_repr():
    analyzer = SpectrumAnalyzer()

    assert repr(analyzer) == "SpectrumAnalyzer()"


