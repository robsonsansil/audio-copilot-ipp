"""
Testes do GainExecutor.

Audio Copilot IPP

M2.2 — Executors
"""

from __future__ import annotations

from src.action_engine.executors.executor import Executor
from src.action_engine.executors.gain_executor import GainExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


def test_gain_executor_inherits_executor() -> None:
    """
    GainExecutor deve herdar de Executor.
    """
    executor = GainExecutor()

    assert isinstance(executor, Executor)


def test_supports_gain_action() -> None:
    """
    GainExecutor deve suportar ações do tipo GAIN.
    """
    executor = GainExecutor()

    action = Action(
        type=ActionType.GAIN,
    )

    assert executor.supports(action) is True


def test_does_not_support_other_action_types() -> None:
    """
    GainExecutor não deve suportar outros tipos de ação.
    """
    executor = GainExecutor()

    unsupported_types = [
        ActionType.EQ,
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
    executor = GainExecutor()

    action = Action(
        type=ActionType.GAIN,
    )

    result = executor.execute(action)

    assert isinstance(result, ActionResult)
    assert result.success is True
    assert result.executor == "GainExecutor"
    assert result.message == "Gain action executed successfully."


def test_executor_has_no_internal_state() -> None:
    """
    GainExecutor não deve possuir estado interno.
    """
    executor = GainExecutor()

    assert executor.__dict__ == {}


def test_repr() -> None:
    """
    __repr__ deve retornar o nome da classe.
    """
    executor = GainExecutor()

    assert repr(executor) == "GainExecutor()"