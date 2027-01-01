"""
Audio Copilot

Tests — LPFExecutor
"""

from __future__ import annotations

from src.action_engine.executors.lpf_executor import LPFExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


class TestLPFExecutor:
    """
    Testes do LPFExecutor.
    """

    def test_supports_returns_true_for_lpf_action(self):
        """
        Deve suportar ações do tipo LPF.
        """
        executor = LPFExecutor()

        action = Action(type=ActionType.LPF)

        assert executor.supports(action) is True

    def test_supports_returns_false_for_other_action_type(self):
        """
        Não deve suportar outros tipos de ação.
        """
        executor = LPFExecutor()

        action = Action(type=ActionType.GAIN)

        assert executor.supports(action) is False

    def test_execute_returns_success_result(self):
        """
        execute() deve retornar ActionResult de sucesso.
        """
        executor = LPFExecutor()

        action = Action(type=ActionType.LPF)

        result = executor.execute(action)

        assert isinstance(result, ActionResult)
        assert result.success is True
        assert result.message == "LPF action executed successfully."
        assert result.executor == "LPFExecutor"

    def test_repr(self):
        """
        __repr__ deve utilizar o nome da classe.
        """
        executor = LPFExecutor()

        assert repr(executor) == "LPFExecutor()"


