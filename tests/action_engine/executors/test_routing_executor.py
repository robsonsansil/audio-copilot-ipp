"""
Audio Copilot

Tests — RoutingExecutor
"""

from __future__ import annotations

from src.action_engine.executors.routing_executor import RoutingExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


class TestRoutingExecutor:
    """
    Testes do RoutingExecutor.
    """

    def test_supports_returns_true_for_routing_action(self):
        """
        Deve suportar ações do tipo ROUTING.
        """
        executor = RoutingExecutor()

        action = Action(type=ActionType.ROUTING)

        assert executor.supports(action) is True

    def test_supports_returns_false_for_other_action_type(self):
        """
        Não deve suportar outros tipos de ação.
        """
        executor = RoutingExecutor()

        action = Action(type=ActionType.GAIN)

        assert executor.supports(action) is False

    def test_execute_returns_success_result(self):
        """
        execute() deve retornar ActionResult de sucesso.
        """
        executor = RoutingExecutor()

        action = Action(type=ActionType.ROUTING)

        result = executor.execute(action)

        assert isinstance(result, ActionResult)
        assert result.success is True
        assert result.message == "Routing action executed successfully."
        assert result.executor == "RoutingExecutor"

    def test_repr(self):
        """
        __repr__ deve utilizar o nome da classe.
        """
        executor = RoutingExecutor()

        assert repr(executor) == "RoutingExecutor()"


