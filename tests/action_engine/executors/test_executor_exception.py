"""
Audio Copilot

Tests — Executor Exceptions

M2.2 — Executor Exceptions

Testes unitários das exceções oficiais utilizadas pelo Action Engine.
"""

from __future__ import annotations

import pytest

from action_engine.executors.executor_exception import (
    ExecutorError,
    ExecutorExecutionError,
    ExecutorNotFoundError,
)


class TestExecutorError:
    """Testes da exceção base ExecutorError."""

    def test_inherits_from_exception(self):
        """ExecutorError deve herdar de Exception."""
        assert issubclass(ExecutorError, Exception)

    def test_can_be_raised(self):
        """A exceção deve poder ser lançada."""
        with pytest.raises(ExecutorError):
            raise ExecutorError("Executor error")


class TestExecutorNotFoundError:
    """Testes da exceção ExecutorNotFoundError."""

    def test_inherits_from_executor_error(self):
        """ExecutorNotFoundError deve herdar de ExecutorError."""
        assert issubclass(ExecutorNotFoundError, ExecutorError)

    def test_can_be_raised(self):
        """A exceção deve poder ser lançada."""
        with pytest.raises(ExecutorNotFoundError):
            raise ExecutorNotFoundError("Executor not found")


class TestExecutorExecutionError:
    """Testes da exceção ExecutorExecutionError."""

    def test_inherits_from_executor_error(self):
        """ExecutorExecutionError deve herdar de ExecutorError."""
        assert issubclass(ExecutorExecutionError, ExecutorError)

    def test_can_be_raised(self):
        """A exceção deve poder ser lançada."""
        with pytest.raises(ExecutorExecutionError):
            raise ExecutorExecutionError("Execution failed")


