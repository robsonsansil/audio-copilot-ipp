"""
Audio Copilot

Tests — GateExecutor
"""

from __future__ import annotations

from src.action_engine.executors.gate_executor import GateExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


class TestGateExecutor:
    """
    Testes do GateExecutor.
    """

    def test_supports_returns_true_for_gate_action(self):
        """
        Deve suportar ações do tipo GATE.
        """
        executor = GateExecutor()

        action = Action(type=ActionType.GATE)

        assert executor.supports(action) is True

    def test_supports_returns_false_for_other_action_type(self):
        """
        Não deve suportar outros tipos de ação.
        """
        executor = GateExecutor()

        action = Action(type=ActionType.GAIN)

        assert executor.supports(action) is False

    def test_execute_returns_success_result(self):
        """
        execute() deve retornar ActionResult de sucesso.
        """
        executor = GateExecutor()

        action = Action(type=ActionType.GATE)

        result = executor.execute(action)

        assert isinstance(result, ActionResult)
        assert result.success is True
        assert result.message == "Gate action executed successfully."
        assert result.executor == "GateExecutor"

    def test_repr(self):
        """
        __repr__ deve utilizar o nome da classe.
        """
        executor = GateExecutor()

        assert repr(executor) == "GateExecutor()"


