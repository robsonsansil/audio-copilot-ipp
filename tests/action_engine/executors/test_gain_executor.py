"""
Audio Copilot

Tests — GainExecutor
"""

from __future__ import annotations

from src.action_engine.executors.gain_executor import GainExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


class TestGainExecutor:
    """
    Testes do GainExecutor.
    """

    def test_supports_returns_true_for_gain_action(self):
        """
        Deve suportar ações do tipo GAIN.
        """
        executor = GainExecutor()

        action = Action(type=ActionType.GAIN)

        assert executor.supports(action) is True

    def test_supports_returns_false_for_other_action_type(self):
        """
        Não deve suportar outros tipos de ação.
        """
        executor = GainExecutor()

        action = Action(type=ActionType.MUTE)

        assert executor.supports(action) is False

    def test_execute_returns_success_result(self):
        """
        execute() deve retornar ActionResult de sucesso.
        """
        executor = GainExecutor()

        action = Action(type=ActionType.GAIN)

        result = executor.execute(action)

        assert isinstance(result, ActionResult)
        assert result.success is True
        assert result.message == "Gain action executed successfully."
        assert result.executor == "GainExecutor"

    def test_repr(self):
        """
        __repr__ deve utilizar o nome da classe.
        """
        executor = GainExecutor()

        assert repr(executor) == "GainExecutor()"


