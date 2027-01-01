"""
Audio Copilot

I-105.1 — Live Audio Intelligence
Tests: Context Model
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.models.context import Context


def test_create_context():
    context = Context(
        context_type="worship",
    )

    assert isinstance(context, Context)


def test_preserves_context_type():
    context = Context(
        context_type="sermon",
    )

    assert context.context_type == "sermon"


def test_default_confidence():
    context = Context(
        context_type="prayer",
    )

    assert context.confidence == 0.0


def test_preserves_confidence():
    context = Context(
        context_type="communion",
        confidence=0.94,
    )

    assert context.confidence == 0.94


def test_default_timestamp():
    before = datetime.now(UTC)

    context = Context(
        context_type="announcements",
    )

    after = datetime.now(UTC)

    assert before <= context.timestamp <= after


def test_preserves_timestamp():
    timestamp = datetime.now(UTC)

    context = Context(
        context_type="worship",
        timestamp=timestamp,
    )

    assert context.timestamp == timestamp


def test_default_metadata():
    context = Context(
        context_type="sermon",
    )

    assert context.metadata == {}


def test_preserves_metadata():
    metadata = {
        "source": "ContextEngine",
        "intent_count": 8,
    }

    context = Context(
        context_type="worship",
        metadata=metadata,
    )

    assert context.metadata == metadata


def test_repr():
    context = Context(
        context_type="prayer",
        confidence=0.91,
    )

    assert repr(context) == (
        "Context("
        "context_type='prayer', "
        "confidence=0.91)"
    )


