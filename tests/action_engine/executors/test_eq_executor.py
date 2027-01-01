"""
Audio Copilot

Tests — EQExecutor
"""

from __future__ import annotations

from src.action_engine.executors.eq_executor import EQExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


class TestEQExecutor:
    """
    Testes do EQExecutor.
    """

    def test_supports_returns_true_for_eq_action(self):
        """
        Deve suportar ações do tipo EQ.
        """
        executor = EQExecutor()

        action = Action(type=ActionType.EQ)

        assert executor.supports(action) is True

    def test_supports_returns_false_for_other_action_type(self):
        """
        Não deve suportar outros tipos de ação.
        """
        executor = EQExecutor()

        action = Action(type=ActionType.GAIN)

        assert executor.supports(action) is False

    def test_execute_returns_success_result(self):
        """
        execute() deve retornar ActionResult de sucesso.
        """
        executor = EQExecutor()

        action = Action(type=ActionType.EQ)

        result = executor.execute(action)

        assert isinstance(result, ActionResult)
        assert result.success is True
        assert result.message == "EQ action executed successfully."
        assert result.executor == "EQExecutor"

    def test_repr(self):
        """
        __repr__ deve utilizar o nome da classe.
        """
        executor = EQExecutor()

        assert repr(executor) == "EQExecutor()"


