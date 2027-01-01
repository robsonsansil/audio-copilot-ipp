"""
Audio Copilot

I-105.4 — Context Engine
Tests: Context Probability Calculator
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.context_engine.context_probability_calculator import (
    ContextProbabilityCalculator,
)
from live_audio_intelligence.models.intent import Intent


def _intent(confidence: float) -> Intent:
    return Intent(
        intent_type="speech_activity",
        channel=1,
        confidence=confidence,
        timestamp=datetime.now(UTC),
    )


def test_create_context_probability_calculator():
    calculator = ContextProbabilityCalculator()

    assert isinstance(
        calculator,
        ContextProbabilityCalculator,
    )


def test_calculate_empty_returns_zero():
    calculator = ContextProbabilityCalculator()

    assert calculator.calculate([]) == 0.0


def test_calculate_single_intent():
    calculator = ContextProbabilityCalculator()

    probability = calculator.calculate(
        [
            _intent(0.80),
        ]
    )

    assert probability == 0.80


def test_calculate_average_of_two_intents():
    calculator = ContextProbabilityCalculator()

    probability = calculator.calculate(
        [
            _intent(0.80),
            _intent(0.60),
        ]
    )

    assert probability == 0.70


def test_calculate_average_of_multiple_intents():
    calculator = ContextProbabilityCalculator()

    probability = calculator.calculate(
        [
            _intent(0.90),
            _intent(0.80),
            _intent(0.70),
            _intent(0.60),
        ]
    )

    assert probability == 0.75


def test_probability_never_less_than_zero():
    calculator = ContextProbabilityCalculator()

    probability = calculator.calculate(
        [
            _intent(-1.0),
        ]
    )

    assert probability == 0.0


def test_probability_never_greater_than_one():
    calculator = ContextProbabilityCalculator()

    probability = calculator.calculate(
        [
            _intent(2.0),
        ]
    )

    assert probability == 1.0


def test_repr():
    calculator = ContextProbabilityCalculator()

    assert repr(calculator) == (
        "ContextProbabilityCalculator()"
    )


