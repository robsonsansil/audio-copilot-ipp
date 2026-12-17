"""
Testes do módulo rollback_exception.py
"""

import pytest

from src.action_engine.rollback.rollback_exception import (
    InvalidSnapshotError,
    RollbackError,
)


def test_rollback_error_inherits_exception():
    """RollbackError deve herdar de Exception."""

    assert issubclass(RollbackError, Exception)


def test_invalid_snapshot_error_inherits_rollback_error():
    """InvalidSnapshotError deve herdar de RollbackError."""

    assert issubclass(InvalidSnapshotError, RollbackError)


def test_raise_rollback_error():
    """Deve ser possível lançar RollbackError."""

    with pytest.raises(RollbackError):
        raise RollbackError("Rollback failed.")


def test_raise_invalid_snapshot_error():
    """Deve ser possível lançar InvalidSnapshotError."""

    with pytest.raises(InvalidSnapshotError):
        raise InvalidSnapshotError("Invalid snapshot.")


def test_rollback_error_message():
    """RollbackError deve preservar a mensagem."""

    message = "Rollback failed."

    with pytest.raises(RollbackError) as exc:
        raise RollbackError(message)

    assert str(exc.value) == message


def test_invalid_snapshot_error_message():
    """InvalidSnapshotError deve preservar a mensagem."""

    message = "Invalid snapshot."

    with pytest.raises(InvalidSnapshotError) as exc:
        raise InvalidSnapshotError(message)

    assert str(exc.value) == message


def test_repr():
    """repr() das exceções deve conter o nome da classe."""

    assert "RollbackError" in repr(RollbackError("Rollback failed."))
    assert "InvalidSnapshotError" in repr(
        InvalidSnapshotError("Invalid snapshot.")
    )