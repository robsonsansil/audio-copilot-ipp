"""
Audio Copilot

M2.4 — Snapshot Exceptions

Testes unitários das exceções oficiais utilizadas pelo Snapshot Engine.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.action_engine.snapshot.snapshot_exception import (
    InvalidStateError,
    SnapshotCreationError,
    SnapshotError,
)


class TestSnapshotError:
    """
    Testes da exceção base SnapshotError.
    """

    def test_inherits_from_exception(self):
        """
        SnapshotError deve herdar de Exception.
        """
        assert issubclass(SnapshotError, Exception)

    def test_can_be_raised(self):
        """
        Deve ser possível lançar SnapshotError.
        """
        with pytest.raises(SnapshotError):
            raise SnapshotError("Snapshot failure.")


class TestInvalidStateError:
    """
    Testes da exceção InvalidStateError.
    """

    def test_inherits_from_snapshot_error(self):
        """
        InvalidStateError deve herdar de SnapshotError.
        """
        assert issubclass(InvalidStateError, SnapshotError)

    def test_can_be_raised(self):
        """
        Deve ser possível lançar InvalidStateError.
        """
        with pytest.raises(InvalidStateError):
            raise InvalidStateError("Invalid state.")


class TestSnapshotCreationError:
    """
    Testes da exceção SnapshotCreationError.
    """

    def test_inherits_from_snapshot_error(self):
        """
        SnapshotCreationError deve herdar de SnapshotError.
        """
        assert issubclass(SnapshotCreationError, SnapshotError)

    def test_can_be_raised(self):
        """
        Deve ser possível lançar SnapshotCreationError.
        """
        with pytest.raises(SnapshotCreationError):
            raise SnapshotCreationError("Snapshot creation failed.")


