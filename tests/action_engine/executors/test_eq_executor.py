"""
Testes do EQExecutor.

Audio Copilot IPP

M2.2 — Executors
"""

from __future__ import annotations

from src.action_engine.executors.executor import Executor
from src.action_engine.executors.eq_executor import EQExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


def test_eq_executor_inherits_executor() -> None:
    """
    EQExecutor deve herdar de Executor.
    """
    executor = EQExecutor()

    assert isinstance(executor, Executor)


def test_supports_eq_action() -> None:
    """
    EQExecutor deve suportar ações do tipo EQ.
    """
    executor = EQExecutor()

    action = Action(
        type=ActionType.EQ,
    )

    assert executor.supports(action) is True


def test_does_not_support_other_action_types() -> None:
    """
    EQExecutor não deve suportar outros tipos de ação.
    """
    executor = EQExecutor()

    unsupported_types = [
        ActionType.GAIN,
        ActionType.COMPRESSOR,
        ActionType.GATE,
        ActionType.HPF,
        ActionType.LPF,
        ActionType.AUX,
        ActionType.FX,
        ActionType.PAN,
        ActionType.ROUTING,
        ActionType.SNAPSHOT,
        ActionType.MUTE,
    ]

    for action_type in unsupported_types:
        action = Action(type=action_type)
        assert executor.supports(action) is False


def test_execute_returns_action_result() -> None:
    """
    execute() deve retornar um ActionResult válido.
    """
    executor = EQExecutor()

    action = Action(
        type=ActionType.EQ,
    )

    result = executor.execute(action)

    assert isinstance(result, ActionResult)
    assert result.success is True
    assert result.executor == "EQExecutor"
    assert result.message == "EQ action executed successfully."


def test_executor_has_no_internal_state() -> None:
    """
    EQExecutor não deve possuir estado interno.
    """
    executor = EQExecutor()

    assert executor.__dict__ == {}


def test_repr() -> None:
    """
    __repr__ deve retornar o nome da classe.
    """
    executor = EQExecutor()

    assert repr(executor) == "EQExecutor()"