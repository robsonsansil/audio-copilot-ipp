"""
Audio Copilot

Tests — Executor Base
"""

from __future__ import annotations

import pytest

from src.action_engine.executors.executor import Executor
from src.action_engine.models.action_result import ActionResult


class DummyExecutor(Executor):
    """
    Executor fictício utilizado apenas para testes.
    """

    def supports(self, action) -> bool:
        return True

    def execute(self, action) -> ActionResult:
        return ActionResult(success=True)


class IncompleteExecutor(Executor):
    """
    Executor propositalmente incompleto.
    """

    pass


class TestExecutor:
    """
    Testes da classe base Executor.
    """

    def test_executor_cannot_be_instantiated_directly(self):
        """
        Executor é abstrato.
        """
        with pytest.raises(TypeError):
            Executor()

    def test_incomplete_executor_cannot_be_instantiated(self):
        """
        Classes derivadas devem implementar todos
        os métodos abstratos.
        """
        with pytest.raises(TypeError):
            IncompleteExecutor()

    def test_dummy_executor_supports(self):
        """
        supports() deve retornar o valor implementado
        pela classe concreta.
        """
        executor = DummyExecutor()

        assert executor.supports(None) is True

    def test_dummy_executor_execute_returns_action_result(self):
        """
        execute() deve retornar ActionResult.
        """
        executor = DummyExecutor()

        result = executor.execute(None)

        assert isinstance(result, ActionResult)
        assert result.success is True

    def test_repr(self):
        """
        __repr__ deve utilizar o nome da classe.
        """
        executor = DummyExecutor()

        assert repr(executor) == "DummyExecutor()"


