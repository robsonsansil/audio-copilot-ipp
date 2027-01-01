"""
Audio Copilot

I-105.4 — Context Engine
Tests: Context Stabilizer
"""

from __future__ import annotations

from live_audio_intelligence.context_engine.context_stabilizer import (
    ContextStabilizer,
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


def test_create_context_stabilizer():
    stabilizer = ContextStabilizer()

    assert isinstance(stabilizer, ContextStabilizer)


def test_stabilize_empty_list():
    stabilizer = ContextStabilizer()

    result = stabilizer.stabilize([])

    assert result == []


def test_stabilize_single_intent():
    stabilizer = ContextStabilizer()

    intents = [
        _intent(),
    ]

    result = stabilizer.stabilize(intents)

    assert len(result) == 1
    assert result[0] is intents[0]


def test_stabilize_multiple_intents():
    stabilizer = ContextStabilizer()

    intents = [
        _intent("speech_activity"),
        _intent("vocal_activity"),
        _intent("instrument_activity"),
    ]

    result = stabilizer.stabilize(intents)

    assert len(result) == 3


def test_preserves_order():
    stabilizer = ContextStabilizer()

    intent1 = _intent("speech_activity")
    intent2 = _intent("instrument_activity")
    intent3 = _intent("feedback_activity")

    result = stabilizer.stabilize(
        [
            intent1,
            intent2,
            intent3,
        ]
    )

    assert result[0] is intent1
    assert result[1] is intent2
    assert result[2] is intent3


def test_preserves_reference():
    stabilizer = ContextStabilizer()

    intents = [
        _intent(),
        _intent(),
    ]

    result = stabilizer.stabilize(intents)

    assert result is intents


def test_returns_list():
    stabilizer = ContextStabilizer()

    result = stabilizer.stabilize(
        [
            _intent(),
        ]
    )

    assert isinstance(result, list)


def test_does_not_modify_confidence():
    stabilizer = ContextStabilizer()

    intents = [
        _intent(confidence=0.91),
    ]

    result = stabilizer.stabilize(intents)

    assert result[0].confidence == 0.91


def test_repr():
    stabilizer = ContextStabilizer()

    assert repr(stabilizer) == "ContextStabilizer()"


