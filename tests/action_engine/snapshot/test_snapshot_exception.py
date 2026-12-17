"""
Audio Copilot IPP
Action Engine - M2.6 Snapshot Manager

test_snapshot_exception.py

Testes unitários da exceção oficial do Snapshot Manager.

Autor: Audio Copilot IPP
"""

from __future__ import annotations

import pytest

from src.action_engine.snapshot.snapshot_exception import SnapshotError


def test_snapshot_error_inherits_exception() -> None:
    """
    SnapshotError deve herdar de Exception.
    """
    assert issubclass(SnapshotError, Exception)


def test_raise_snapshot_error() -> None:
    """
    Deve ser possível lançar SnapshotError.
    """
    with pytest.raises(SnapshotError):
        raise SnapshotError("Snapshot operation failed.")


def test_snapshot_error_message() -> None:
    """
    A mensagem da exceção deve ser preservada.
    """
    message = "Snapshot operation failed."

    with pytest.raises(SnapshotError) as exc:
        raise SnapshotError(message)

    assert str(exc.value) == message


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """
    error = SnapshotError("Snapshot operation failed.")

    representation = repr(error)

    assert "SnapshotError" in representation
    assert "Snapshot operation failed." in representation