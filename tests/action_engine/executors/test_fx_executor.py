"""
Audio Copilot

Tests — FXExecutor
"""

from __future__ import annotations

from src.action_engine.executors.fx_executor import FXExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


class TestFXExecutor:
    """
    Testes do FXExecutor.
    """

    def test_supports_returns_true_for_fx_action(self):
        """
        Deve suportar ações do tipo FX.
        """
        executor = FXExecutor()

        action = Action(type=ActionType.FX)

        assert executor.supports(action) is True

    def test_supports_returns_false_for_other_action_type(self):
        """
        Não deve suportar outros tipos de ação.
        """
        executor = FXExecutor()

        action = Action(type=ActionType.GAIN)

        assert executor.supports(action) is False

    def test_execute_returns_success_result(self):
        """
        execute() deve retornar ActionResult de sucesso.
        """
        executor = FXExecutor()

        action = Action(type=ActionType.FX)

        result = executor.execute(action)

        assert isinstance(result, ActionResult)
        assert result.success is True
        assert result.message == "FX action executed successfully."
        assert result.executor == "FXExecutor"

    def test_repr(self):
        """
        __repr__ deve utilizar o nome da classe.
        """
        executor = FXExecutor()

        assert repr(executor) == "FXExecutor()"


