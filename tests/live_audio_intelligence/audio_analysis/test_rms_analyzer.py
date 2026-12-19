"""
Audio Copilot IPP

Tests for RMSAnalyzer.
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.audio_analysis.rms_analyzer import RMSAnalyzer
from live_audio_intelligence.models.audio_event import AudioEvent
from live_audio_intelligence.models.evidence import Evidence


def test_create_rms_analyzer():
    analyzer = RMSAnalyzer()

    assert isinstance(analyzer, RMSAnalyzer)


def test_analyze_returns_evidence():
    analyzer = RMSAnalyzer()

    event = AudioEvent(
        event_type="rms_growth",
        channel=5,
        intensity=0.82,
    )

    evidence = analyzer.analyze(event)

    assert isinstance(evidence, Evidence)


def test_analyze_preserves_channel():
    analyzer = RMSAnalyzer()

    event = AudioEvent(
        event_type="rms_growth",
        channel=12,
        intensity=0.45,
    )

    evidence = analyzer.analyze(event)

    assert evidence.channel == 12


def test_analyze_preserves_intensity_as_value():
    analyzer = RMSAnalyzer()

    event = AudioEvent(
        event_type="rms_growth",
        channel=3,
        intensity=0.91,
    )

    evidence = analyzer.analyze(event)

    assert evidence.value == 0.91


def test_analyze_preserves_timestamp():
    analyzer = RMSAnalyzer()

    timestamp = datetime.now(UTC)

    event = AudioEvent(
        event_type="rms_growth",
        channel=1,
        intensity=0.70,
        timestamp=timestamp,
    )

    evidence = analyzer.analyze(event)

    assert evidence.timestamp == timestamp


def test_analyze_sets_confidence_to_one():
    analyzer = RMSAnalyzer()

    event = AudioEvent(
        event_type="rms_growth",
        channel=8,
        intensity=0.33,
    )

    evidence = analyzer.analyze(event)

    assert evidence.confidence == 1.0


def test_metadata_contains_source_and_event_type():
    analyzer = RMSAnalyzer()

    event = AudioEvent(
        event_type="rms_growth",
        channel=9,
        intensity=0.52,
    )

    evidence = analyzer.analyze(event)

    assert evidence.metadata["source"] == "RMSAnalyzer"
    assert evidence.metadata["event_type"] == "rms_growth"


def test_repr():
    analyzer = RMSAnalyzer()

    assert repr(analyzer) == "RMSAnalyzer()"