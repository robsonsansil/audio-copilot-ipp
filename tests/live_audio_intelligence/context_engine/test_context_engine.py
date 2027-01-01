"""
Audio Copilot

I-105.4 — Context Engine
Tests: Context Engine
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.context_engine.context_engine import (
    ContextEngine,
)
from live_audio_intelligence.models.context import Context
from live_audio_intelligence.models.intent import Intent


def _intent(
    intent_type: str = "speech_activity",
    channel: int = 1,
    confidence: float = 0.80,
    timestamp: datetime | None = None,
) -> Intent:
    if timestamp is None:
        timestamp = datetime.now(UTC)

    return Intent(
        intent_type=intent_type,
        channel=channel,
        confidence=confidence,
        timestamp=timestamp,
    )


def test_create_context_engine():
    engine = ContextEngine()

    assert isinstance(engine, ContextEngine)


def test_process_empty_returns_empty_list():
    engine = ContextEngine()

    contexts = engine.process([])

    assert contexts == []


def test_process_returns_list():
    engine = ContextEngine()

    contexts = engine.process(
        [
            _intent(),
        ]
    )

    assert isinstance(contexts, list)


def test_process_returns_context_objects():
    engine = ContextEngine()

    contexts = engine.process(
        [
            _intent(),
        ]
    )

    assert all(
        isinstance(context, Context)
        for context in contexts
    )


def test_process_returns_one_context_per_detector():
    engine = ContextEngine()

    contexts = engine.process(
        [
            _intent(),
        ]
    )

    assert len(contexts) == len(engine.detectors)


def test_process_preserves_probability():
    engine = ContextEngine()

    intents = [
        _intent(confidence=0.90),
        _intent(confidence=0.90),
    ]

    contexts = engine.process(intents)

    assert all(
        context.confidence == 0.90
        for context in contexts
    )


def test_process_preserves_timestamp():
    engine = ContextEngine()

    timestamp = datetime.now(UTC)

    contexts = engine.process(
        [
            _intent(timestamp=timestamp),
        ]
    )

    assert all(
        context.timestamp == timestamp
        for context in contexts
    )


def test_context_types_are_unique():
    engine = ContextEngine()

    contexts = engine.process(
        [
            _intent(),
        ]
    )

    context_types = {
        context.context_type
        for context in contexts
    }

    assert len(context_types) == len(contexts)


def test_repr():
    engine = ContextEngine()

    assert repr(engine) == (
        "ContextEngine("
        f"detectors={len(engine.detectors)})"
    )


