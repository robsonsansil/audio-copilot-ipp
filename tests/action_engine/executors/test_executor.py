"""
Testes do Executor base.

Audio Copilot IPP

M2.2 — Executors
"""

from __future__ import annotations

from src.action_engine.executors.executor import Executor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult


class DummyExecutor(Executor):
    """Executor concreto utilizado apenas para testes."""

    def supports(self, action: Action) -> bool:
        return True

    def execute(self, action: Action) -> ActionResult:
        return ActionResult(
            success=True,
            message="Executed successfully.",
            executor=self.__class__.__name__,
        )


def test_executor_is_abstract() -> None:
    """
    A classe Executor não pode ser instanciada diretamente.
    """
    try:
        Executor()  # type: ignore[abstract]
        instantiated = True
    except TypeError:
        instantiated = False

    assert instantiated is False


def test_dummy_executor_inherits_executor() -> None:
    """
    DummyExecutor deve herdar de Executor.
    """
    executor = DummyExecutor()

    assert isinstance(executor, Executor)


def test_supports_returns_bool() -> None:
    """
    supports() deve retornar um booleano.
    """
    executor = DummyExecutor()
    action = Action()

    result = executor.supports(action)

    assert isinstance(result, bool)
    assert result is True


def test_execute_returns_action_result() -> None:
    """
    execute() deve retornar um ActionResult.
    """
    executor = DummyExecutor()
    action = Action()

    result = executor.execute(action)

    assert isinstance(result, ActionResult)
    assert result.success is True
    assert result.executor == "DummyExecutor"


def test_executor_has_no_internal_state() -> None:
    """
    O Executor base não deve possuir atributos próprios.
    """
    executor = DummyExecutor()

    assert executor.__dict__ == {}


def test_repr() -> None:
    """
    __repr__ deve retornar o nome da classe.
    """
    executor = DummyExecutor()

    assert repr(executor) == "DummyExecutor()"