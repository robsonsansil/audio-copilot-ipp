"""
Audio Copilot

I-105.3 — Intent Detection
Tests: Evidence Correlator
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.intent_detection.evidence_correlator import (
    EvidenceCorrelator,
)
from live_audio_intelligence.models.evidence import Evidence


def _evidence(
    channel: int,
    evidence_type: str = "test",
) -> Evidence:
    return Evidence(
        evidence_type=evidence_type,
        channel=channel,
        value=0.50,
        confidence=1.00,
        timestamp=datetime.now(UTC),
        metadata={},
    )


def test_create_evidence_correlator():
    correlator = EvidenceCorrelator()

    assert isinstance(correlator, EvidenceCorrelator)


def test_correlate_empty_list():
    correlator = EvidenceCorrelator()

    groups = correlator.correlate([])

    assert groups == {}


def test_correlate_single_evidence():
    correlator = EvidenceCorrelator()

    evidences = [
        _evidence(channel=1),
    ]

    groups = correlator.correlate(evidences)

    assert len(groups) == 1
    assert 1 in groups
    assert len(groups[1]) == 1


def test_correlate_multiple_evidences_same_channel():
    correlator = EvidenceCorrelator()

    evidences = [
        _evidence(channel=5),
        _evidence(channel=5),
        _evidence(channel=5),
    ]

    groups = correlator.correlate(evidences)

    assert len(groups) == 1
    assert len(groups[5]) == 3


def test_correlate_multiple_channels():
    correlator = EvidenceCorrelator()

    evidences = [
        _evidence(channel=1),
        _evidence(channel=2),
        _evidence(channel=3),
        _evidence(channel=2),
        _evidence(channel=1),
    ]

    groups = correlator.correlate(evidences)

    assert len(groups) == 3

    assert len(groups[1]) == 2
    assert len(groups[2]) == 2
    assert len(groups[3]) == 1


def test_preserve_original_evidence_objects():
    correlator = EvidenceCorrelator()

    evidence = _evidence(channel=7)

    groups = correlator.correlate([evidence])

    assert groups[7][0] is evidence


def test_repr():
    correlator = EvidenceCorrelator()

    assert repr(correlator) == "EvidenceCorrelator()"


