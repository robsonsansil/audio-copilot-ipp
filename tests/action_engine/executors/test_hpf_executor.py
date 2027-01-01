"""
Audio Copilot

Tests — HPFExecutor
"""

from __future__ import annotations

from src.action_engine.executors.hpf_executor import HPFExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


class TestHPFExecutor:
    """
    Testes do HPFExecutor.
    """

    def test_supports_returns_true_for_hpf_action(self):
        """
        Deve suportar ações do tipo HPF.
        """
        executor = HPFExecutor()

        action = Action(type=ActionType.HPF)

        assert executor.supports(action) is True

    def test_supports_returns_false_for_other_action_type(self):
        """
        Não deve suportar outros tipos de ação.
        """
        executor = HPFExecutor()

        action = Action(type=ActionType.GAIN)

        assert executor.supports(action) is False

    def test_execute_returns_success_result(self):
        """
        execute() deve retornar ActionResult de sucesso.
        """
        executor = HPFExecutor()

        action = Action(type=ActionType.HPF)

        result = executor.execute(action)

        assert isinstance(result, ActionResult)
        assert result.success is True
        assert result.message == "HPF action executed successfully."
        assert result.executor == "HPFExecutor"

    def test_repr(self):
        """
        __repr__ deve utilizar o nome da classe.
        """
        executor = HPFExecutor()

        assert repr(executor) == "HPFExecutor()"


