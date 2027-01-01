"""
Audio Copilot

I-105.4 — Context Engine
Tests: Context Correlator
"""

from __future__ import annotations

from live_audio_intelligence.context_engine.context_correlator import (
    ContextCorrelator,
)
from live_audio_intelligence.models.intent import Intent


def _intent(
    intent_type: str = "speech_activity",
    channel: int = 1,
    confidence: float = 0.80,
) -> Intent:
    return Intent(
        intent_type=intent_type,
        channel=channel,
        confidence=confidence,
    )


def test_create_context_correlator():
    correlator = ContextCorrelator()

    assert isinstance(correlator, ContextCorrelator)


def test_correlate_empty_returns_empty_list():
    correlator = ContextCorrelator()

    groups = correlator.correlate([])

    assert groups == []


def test_correlate_single_intent():
    correlator = ContextCorrelator()

    intents = [
        _intent(),
    ]

    groups = correlator.correlate(intents)

    assert len(groups) == 1
    assert len(groups[0]) == 1
    assert groups[0][0] is intents[0]


def test_correlate_multiple_intents():
    correlator = ContextCorrelator()

    intents = [
        _intent("speech_activity"),
        _intent("vocal_activity"),
        _intent("instrument_activity"),
    ]

    groups = correlator.correlate(intents)

    assert len(groups) == 1
    assert len(groups[0]) == 3


def test_preserves_order():
    correlator = ContextCorrelator()

    intent1 = _intent("speech_activity")
    intent2 = _intent("instrument_activity")
    intent3 = _intent("feedback_activity")

    groups = correlator.correlate(
        [
            intent1,
            intent2,
            intent3,
        ]
    )

    assert groups[0][0] is intent1
    assert groups[0][1] is intent2
    assert groups[0][2] is intent3


def test_preserves_reference():
    correlator = ContextCorrelator()

    intents = [
        _intent(),
        _intent(),
    ]

    groups = correlator.correlate(intents)

    assert groups[0] is intents


def test_group_is_list():
    correlator = ContextCorrelator()

    groups = correlator.correlate(
        [
            _intent(),
        ]
    )

    assert isinstance(groups[0], list)


def test_returns_list_of_lists():
    correlator = ContextCorrelator()

    groups = correlator.correlate(
        [
            _intent(),
        ]
    )

    assert isinstance(groups, list)
    assert isinstance(groups[0], list)


def test_repr():
    correlator = ContextCorrelator()

    assert repr(correlator) == "ContextCorrelator()"


