"""
Testes unitários do RoutingExecutor.

Audio Copilot IPP
M2.2 — Executors
"""

from src.action_engine.executors.routing_executor import RoutingExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


def test_supports_routing_action():
    """Deve suportar ações do tipo ROUTING."""
    executor = RoutingExecutor()
    action = Action(type=ActionType.ROUTING)

    assert executor.supports(action) is True


def test_does_not_support_other_action():
    """Não deve suportar outros tipos de ação."""
    executor = RoutingExecutor()
    action = Action(type=ActionType.GAIN)

    assert executor.supports(action) is False


def test_execute_returns_action_result():
    """A execução deve retornar um ActionResult."""
    executor = RoutingExecutor()
    action = Action(type=ActionType.ROUTING)

    result = executor.execute(action)

    assert isinstance(result, ActionResult)


def test_execute_success():
    """A execução simulada deve ser bem-sucedida."""
    executor = RoutingExecutor()
    action = Action(type=ActionType.ROUTING)

    result = executor.execute(action)

    assert result.success is True
    assert result.executor == "RoutingExecutor"


def test_execute_message():
    """A mensagem retornada deve ser a esperada."""
    executor = RoutingExecutor()
    action = Action(type=ActionType.ROUTING)

    result = executor.execute(action)

    assert result.message == "Routing action executed successfully."


def test_repr():
    """__repr__ deve retornar representação legível."""
    executor = RoutingExecutor()

    assert repr(executor) == "RoutingExecutor()"