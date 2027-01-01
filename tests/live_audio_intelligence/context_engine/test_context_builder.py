"""
Audio Copilot

I-105.4 — Context Engine
Tests: Context Builder
"""

from __future__ import annotations

from datetime import UTC, datetime

from live_audio_intelligence.context_engine.context_builder import (
    ContextBuilder,
)
from live_audio_intelligence.models.context import Context


def test_create_context_builder():
    builder = ContextBuilder()

    assert isinstance(builder, ContextBuilder)


def test_build_context():
    builder = ContextBuilder()

    context = builder.build(
        context_type="worship",
        confidence=0.91,
    )

    assert isinstance(context, Context)


def test_preserves_context_type():
    builder = ContextBuilder()

    context = builder.build(
        context_type="sermon",
        confidence=0.88,
    )

    assert context.context_type == "sermon"


def test_preserves_confidence():
    builder = ContextBuilder()

    context = builder.build(
        context_type="prayer",
        confidence=0.73,
    )

    assert context.confidence == 0.73


def test_preserves_metadata():
    builder = ContextBuilder()

    metadata = {
        "source": "PrayerContextDetector",
        "intent_count": 4,
    }

    context = builder.build(
        context_type="prayer",
        confidence=0.90,
        metadata=metadata,
    )

    assert context.metadata == metadata


def test_default_metadata():
    builder = ContextBuilder()

    context = builder.build(
        context_type="announcement",
        confidence=0.80,
    )

    assert context.metadata == {}


def test_preserves_timestamp():
    builder = ContextBuilder()

    timestamp = datetime.now(UTC)

    context = builder.build(
        context_type="communion",
        confidence=0.95,
        timestamp=timestamp,
    )

    assert context.timestamp == timestamp


def test_default_timestamp():
    builder = ContextBuilder()

    before = datetime.now(UTC)

    context = builder.build(
        context_type="worship",
        confidence=0.82,
    )

    after = datetime.now(UTC)

    assert before <= context.timestamp <= after


def test_repr():
    builder = ContextBuilder()

    assert repr(builder) == "ContextBuilder()"


