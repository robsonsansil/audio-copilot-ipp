"""
Testes unitários do GateExecutor.

Audio Copilot IPP
M2.2 — Executors
"""

from src.action_engine.executors.gate_executor import GateExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_type import ActionType
from src.action_engine.models.action_result import ActionResult


def test_supports_gate_action():
    """Deve suportar ações do tipo GATE."""
    executor = GateExecutor()
    action = Action(type=ActionType.GATE)

    assert executor.supports(action) is True


def test_does_not_support_other_action():
    """Não deve suportar outros tipos de ação."""
    executor = GateExecutor()
    action = Action(type=ActionType.GAIN)

    assert executor.supports(action) is False


def test_execute_returns_action_result():
    """A execução deve retornar um ActionResult."""
    executor = GateExecutor()
    action = Action(type=ActionType.GATE)

    result = executor.execute(action)

    assert isinstance(result, ActionResult)


def test_execute_success():
    """A execução simulada deve ser bem-sucedida."""
    executor = GateExecutor()
    action = Action(type=ActionType.GATE)

    result = executor.execute(action)

    assert result.success is True
    assert result.executor == "GateExecutor"


def test_execute_message():
    """A mensagem retornada deve ser a esperada."""
    executor = GateExecutor()
    action = Action(type=ActionType.GATE)

    result = executor.execute(action)

    assert result.message == "Gate action executed successfully."


def test_repr():
    """__repr__ deve retornar representação legível."""
    executor = GateExecutor()

    assert repr(executor) == "GateExecutor()"