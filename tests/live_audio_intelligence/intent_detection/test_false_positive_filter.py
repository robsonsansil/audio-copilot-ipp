"""
Audio Copilot

I-105.3 — Intent Detection
Tests: False Positive Filter
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.intent_detection.false_positive_filter import (
    FalsePositiveFilter,
)
from live_audio_intelligence.models.evidence import Evidence


def _evidence(confidence: float) -> Evidence:
    return Evidence(
        evidence_type="test",
        channel=1,
        value=0.50,
        confidence=confidence,
        timestamp=datetime.now(UTC),
        metadata={},
    )


def test_create_false_positive_filter():
    filter_ = FalsePositiveFilter()

    assert isinstance(filter_, FalsePositiveFilter)


def test_filter_empty_list():
    filter_ = FalsePositiveFilter()

    result = filter_.filter([])

    assert result == []


def test_filter_keeps_all_valid_evidences():
    filter_ = FalsePositiveFilter()

    evidences = [
        _evidence(0.70),
        _evidence(0.80),
        _evidence(1.00),
    ]

    result = filter_.filter(evidences)

    assert len(result) == 3
    assert result == evidences


def test_filter_removes_low_confidence_evidences():
    filter_ = FalsePositiveFilter()

    evidences = [
        _evidence(0.20),
        _evidence(0.90),
        _evidence(0.30),
        _evidence(0.75),
    ]

    result = filter_.filter(evidences)

    assert len(result) == 2

    assert result[0].confidence == 0.90
    assert result[1].confidence == 0.75


def test_filter_preserves_threshold_value():
    filter_ = FalsePositiveFilter()

    evidences = [
        _evidence(0.49),
        _evidence(0.50),
        _evidence(0.51),
    ]

    result = filter_.filter(evidences)

    assert len(result) == 2
    assert result[0].confidence == 0.50
    assert result[1].confidence == 0.51


def test_filter_custom_threshold():
    filter_ = FalsePositiveFilter()

    evidences = [
        _evidence(0.60),
        _evidence(0.75),
        _evidence(0.95),
    ]

    result = filter_.filter(
        evidences,
        threshold=0.80,
    )

    assert len(result) == 1
    assert result[0].confidence == 0.95


def test_filter_preserves_original_objects():
    filter_ = FalsePositiveFilter()

    evidence = _evidence(0.90)

    result = filter_.filter([evidence])

    assert result[0] is evidence


def test_default_threshold():
    assert FalsePositiveFilter.DEFAULT_THRESHOLD == 0.50


def test_repr():
    filter_ = FalsePositiveFilter()

    assert (
        repr(filter_)
        == "FalsePositiveFilter(threshold=0.50)"
    )


