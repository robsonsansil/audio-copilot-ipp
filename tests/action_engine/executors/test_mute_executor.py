"""
Audio Copilot

Tests — MuteExecutor
"""

from __future__ import annotations

from src.action_engine.executors.mute_executor import MuteExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


class TestMuteExecutor:
    """
    Testes do MuteExecutor.
    """

    def test_supports_returns_true_for_mute_action(self):
        """
        Deve suportar ações do tipo MUTE.
        """
        executor = MuteExecutor()

        action = Action(type=ActionType.MUTE)

        assert executor.supports(action) is True

    def test_supports_returns_false_for_other_action_type(self):
        """
        Não deve suportar outros tipos de ação.
        """
        executor = MuteExecutor()

        action = Action(type=ActionType.GAIN)

        assert executor.supports(action) is False

    def test_execute_returns_success_result(self):
        """
        execute() deve retornar ActionResult de sucesso.
        """
        executor = MuteExecutor()

        action = Action(type=ActionType.MUTE)

        result = executor.execute(action)

        assert isinstance(result, ActionResult)
        assert result.success is True
        assert result.message == "Mute action executed successfully."
        assert result.executor == "MuteExecutor"

    def test_repr(self):
        """
        __repr__ deve utilizar o nome da classe.
        """
        executor = MuteExecutor()

        assert repr(executor) == "MuteExecutor()"


