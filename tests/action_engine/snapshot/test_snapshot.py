"""
Tests for snapshot.py

Audio Copilot IPP
Action Engine - M2.6 Snapshot Manager
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError
from datetime import datetime

import pytest

from src.action_engine.snapshot.snapshot import Snapshot


def test_create_snapshot() -> None:
    """Deve criar um Snapshot corretamente."""

    state = {"gain": 10}

    snapshot = Snapshot(
        snapshot_id="snapshot-001",
        state=state,
    )

    assert snapshot.snapshot_id == "snapshot-001"
    assert snapshot.state is state


def test_timestamp_is_datetime() -> None:
    """O timestamp deve ser um datetime."""

    snapshot = Snapshot(
        snapshot_id="snapshot-001",
        state={},
    )

    assert isinstance(snapshot.timestamp, datetime)


def test_date_property() -> None:
    """A propriedade date deve retornar uma string."""

    snapshot = Snapshot(
        snapshot_id="snapshot-001",
        state={},
    )

    assert isinstance(snapshot.date, str)
    assert len(snapshot.date) == 10


def test_time_property() -> None:
    """A propriedade time deve retornar uma string."""

    snapshot = Snapshot(
        snapshot_id="snapshot-001",
        state={},
    )

    assert isinstance(snapshot.time, str)
    assert len(snapshot.time) == 8


def test_preserve_state_reference() -> None:
    """O estado deve ser preservado sem cópia."""

    state = {
        "gain": 5,
        "mute": False,
    }

    snapshot = Snapshot(
        snapshot_id="snapshot-001",
        state=state,
    )

    assert snapshot.state is state


def test_repr() -> None:
    """Deve possuir representação textual."""

    snapshot = Snapshot(
        snapshot_id="snapshot-001",
        state={},
    )

    representation = repr(snapshot)

    assert "Snapshot" in representation
    assert "snapshot-001" in representation


def test_dataclass_is_frozen() -> None:
    """Snapshot deve ser imutável."""

    snapshot = Snapshot(
        snapshot_id="snapshot-001",
        state={},
    )

    with pytest.raises(FrozenInstanceError):
        snapshot.snapshot_id = "snapshot-002"