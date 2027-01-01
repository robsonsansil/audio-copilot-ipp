"""
Audio Copilot

M2.3 — Rollback Exceptions

Testes unitários das exceções oficiais do Rollback Engine.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.action_engine.rollback.rollback_exception import (
    InvalidSnapshotError,
    RollbackError,
    RollbackExecutionError,
)


class TestRollbackError:
    """
    Testes da exceção base RollbackError.
    """

    def test_inherits_from_exception(self):
        """
        Deve herdar de Exception.
        """
        assert issubclass(RollbackError, Exception)

    def test_can_be_raised(self):
        """
        Deve permitir ser lançada.
        """
        with pytest.raises(RollbackError):
            raise RollbackError("Rollback error")


class TestInvalidSnapshotError:
    """
    Testes da exceção InvalidSnapshotError.
    """

    def test_inherits_from_rollback_error(self):
        """
        Deve herdar de RollbackError.
        """
        assert issubclass(InvalidSnapshotError, RollbackError)

    def test_can_be_raised(self):
        """
        Deve permitir ser lançada.
        """
        with pytest.raises(InvalidSnapshotError):
            raise InvalidSnapshotError("Invalid snapshot")


class TestRollbackExecutionError:
    """
    Testes da exceção RollbackExecutionError.
    """

    def test_inherits_from_rollback_error(self):
        """
        Deve herdar de RollbackError.
        """
        assert issubclass(RollbackExecutionError, RollbackError)

    def test_can_be_raised(self):
        """
        Deve permitir ser lançada.
        """
        with pytest.raises(RollbackExecutionError):
            raise RollbackExecutionError("Rollback execution failed")


