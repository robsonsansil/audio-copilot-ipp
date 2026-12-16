"""
Testes unitários do PanExecutor.

Audio Copilot IPP
M2.2 — Executors
"""

from src.action_engine.executors.pan_executor import PanExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


def test_supports_pan_action():
    """Deve suportar ações do tipo PAN."""
    executor = PanExecutor()
    action = Action(type=ActionType.PAN)

    assert executor.supports(action) is True


def test_does_not_support_other_action():
    """Não deve suportar outros tipos de ação."""
    executor = PanExecutor()
    action = Action(type=ActionType.GAIN)

    assert executor.supports(action) is False


def test_execute_returns_action_result():
    """A execução deve retornar um ActionResult."""
    executor = PanExecutor()
    action = Action(type=ActionType.PAN)

    result = executor.execute(action)

    assert isinstance(result, ActionResult)


def test_execute_success():
    """A execução simulada deve ser bem-sucedida."""
    executor = PanExecutor()
    action = Action(type=ActionType.PAN)

    result = executor.execute(action)

    assert result.success is True
    assert result.executor == "PanExecutor"


def test_execute_message():
    """A mensagem retornada deve ser a esperada."""
    executor = PanExecutor()
    action = Action(type=ActionType.PAN)

    result = executor.execute(action)

    assert result.message == "PAN action executed successfully."


def test_repr():
    """__repr__ deve retornar representação legível."""
    executor = PanExecutor()

    assert repr(executor) == "PanExecutor()"