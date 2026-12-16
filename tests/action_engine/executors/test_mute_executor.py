"""
Testes unitários do MuteExecutor.

Audio Copilot IPP
M2.2 — Executors
"""

from src.action_engine.executors.mute_executor import MuteExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


def test_supports_mute_action():
    """Deve suportar ações do tipo MUTE."""
    executor = MuteExecutor()
    action = Action(type=ActionType.MUTE)

    assert executor.supports(action) is True


def test_does_not_support_other_action():
    """Não deve suportar outros tipos de ação."""
    executor = MuteExecutor()
    action = Action(type=ActionType.GAIN)

    assert executor.supports(action) is False


def test_execute_returns_action_result():
    """A execução deve retornar um ActionResult."""
    executor = MuteExecutor()
    action = Action(type=ActionType.MUTE)

    result = executor.execute(action)

    assert isinstance(result, ActionResult)


def test_execute_success():
    """A execução simulada deve ser bem-sucedida."""
    executor = MuteExecutor()
    action = Action(type=ActionType.MUTE)

    result = executor.execute(action)

    assert result.success is True
    assert result.executor == "MuteExecutor"


def test_execute_message():
    """A mensagem retornada deve ser a esperada."""
    executor = MuteExecutor()
    action = Action(type=ActionType.MUTE)

    result = executor.execute(action)

    assert result.message == "Mute action executed successfully."


def test_repr():
    """__repr__ deve retornar representação legível."""
    executor = MuteExecutor()

    assert repr(executor) == "MuteExecutor()"