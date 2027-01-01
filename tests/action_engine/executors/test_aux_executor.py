"""
Audio Copilot

Tests — AuxExecutor
"""

from __future__ import annotations

from src.action_engine.executors.aux_executor import AuxExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


class TestAuxExecutor:
    """
    Testes do AuxExecutor.
    """

    def test_supports_returns_true_for_aux_action(self):
        """
        Deve suportar ações do tipo AUX.
        """
        executor = AuxExecutor()

        action = Action(type=ActionType.AUX)

        assert executor.supports(action) is True

    def test_supports_returns_false_for_other_action_type(self):
        """
        Não deve suportar outros tipos de ação.
        """
        executor = AuxExecutor()

        action = Action(type=ActionType.GAIN)

        assert executor.supports(action) is False

    def test_execute_returns_success_result(self):
        """
        execute() deve retornar ActionResult de sucesso.
        """
        executor = AuxExecutor()

        action = Action(type=ActionType.AUX)

        result = executor.execute(action)

        assert isinstance(result, ActionResult)
        assert result.success is True
        assert result.message == "AUX action executed successfully."
        assert result.executor == "AuxExecutor"

    def test_repr(self):
        """
        __repr__ deve utilizar o nome da classe.
        """
        executor = AuxExecutor()

        assert repr(executor) == "AuxExecutor()"


