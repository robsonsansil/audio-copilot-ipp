"""
Testes unitários do AuxExecutor.

Audio Copilot IPP
M2.2 — Executors
"""

from src.action_engine.executors.aux_executor import AuxExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


def test_supports_aux_action():
    """Deve suportar ações do tipo AUX."""
    executor = AuxExecutor()
    action = Action(type=ActionType.AUX)

    assert executor.supports(action) is True


def test_does_not_support_other_action():
    """Não deve suportar outros tipos de ação."""
    executor = AuxExecutor()
    action = Action(type=ActionType.GAIN)

    assert executor.supports(action) is False


def test_execute_returns_action_result():
    """A execução deve retornar um ActionResult."""
    executor = AuxExecutor()
    action = Action(type=ActionType.AUX)

    result = executor.execute(action)

    assert isinstance(result, ActionResult)


def test_execute_success():
    """A execução simulada deve ser bem-sucedida."""
    executor = AuxExecutor()
    action = Action(type=ActionType.AUX)

    result = executor.execute(action)

    assert result.success is True
    assert result.executor == "AuxExecutor"


def test_execute_message():
    """A mensagem retornada deve ser a esperada."""
    executor = AuxExecutor()
    action = Action(type=ActionType.AUX)

    result = executor.execute(action)

    assert result.message == "AUX action executed successfully."


def test_repr():
    """__repr__ deve retornar representação legível."""
    executor = AuxExecutor()

    assert repr(executor) == "AuxExecutor()"