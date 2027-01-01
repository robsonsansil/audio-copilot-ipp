"""
Audio Copilot

I-105.3 — Intent Detection
Tests: Probability Calculator
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.intent_detection.probability_calculator import (
    ProbabilityCalculator,
)
from live_audio_intelligence.models.evidence import Evidence


def _evidence(confidence: float) -> Evidence:
    return Evidence(
        evidence_type="test",
        channel=1,
        value=0.5,
        confidence=confidence,
        timestamp=datetime.now(UTC),
        metadata={},
    )


def test_create_probability_calculator():
    calculator = ProbabilityCalculator()

    assert isinstance(calculator, ProbabilityCalculator)


def test_calculate_empty_list_returns_zero():
    calculator = ProbabilityCalculator()

    probability = calculator.calculate([])

    assert probability == 0.0


def test_calculate_single_evidence():
    calculator = ProbabilityCalculator()

    evidences = [
        _evidence(0.80),
    ]

    probability = calculator.calculate(evidences)

    assert probability == 0.80


def test_calculate_average_probability():
    calculator = ProbabilityCalculator()

    evidences = [
        _evidence(1.00),
        _evidence(0.50),
        _evidence(0.25),
    ]

    probability = calculator.calculate(evidences)

    assert probability == 0.5833333333333334


def test_probability_is_never_greater_than_one():
    calculator = ProbabilityCalculator()

    evidences = [
        _evidence(1.50),
        _evidence(2.00),
    ]

    probability = calculator.calculate(evidences)

    assert probability == 1.0


def test_probability_is_never_negative():
    calculator = ProbabilityCalculator()

    evidences = [
        _evidence(-1.0),
        _evidence(-2.0),
    ]

    probability = calculator.calculate(evidences)

    assert probability == 0.0


def test_repr():
    calculator = ProbabilityCalculator()

    assert repr(calculator) == "ProbabilityCalculator()"


