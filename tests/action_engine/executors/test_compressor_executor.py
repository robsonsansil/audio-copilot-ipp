"""
Testes do CompressorExecutor.

Audio Copilot IPP

M2.2 — Executors
"""

from __future__ import annotations

from src.action_engine.executors.compressor_executor import CompressorExecutor
from src.action_engine.executors.executor import Executor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


def test_compressor_executor_inherits_executor() -> None:
    """
    CompressorExecutor deve herdar de Executor.
    """
    executor = CompressorExecutor()

    assert isinstance(executor, Executor)


def test_supports_compressor_action() -> None:
    """
    CompressorExecutor deve suportar ações do tipo COMPRESSOR.
    """
    executor = CompressorExecutor()

    action = Action(
        type=ActionType.COMPRESSOR,
    )

    assert executor.supports(action) is True


def test_does_not_support_other_action_types() -> None:
    """
    CompressorExecutor não deve suportar outros tipos de ação.
    """
    executor = CompressorExecutor()

    unsupported_types = [
        ActionType.GAIN,
        ActionType.EQ,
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
    executor = CompressorExecutor()

    action = Action(
        type=ActionType.COMPRESSOR,
    )

    result = executor.execute(action)

    assert isinstance(result, ActionResult)
    assert result.success is True
    assert result.executor == "CompressorExecutor"
    assert result.message == "Compressor action executed successfully."


def test_executor_has_no_internal_state() -> None:
    """
    CompressorExecutor não deve possuir estado interno.
    """
    executor = CompressorExecutor()

    assert executor.__dict__ == {}


def test_repr() -> None:
    """
    __repr__ deve retornar o nome da classe.
    """
    executor = CompressorExecutor()

    assert repr(executor) == "CompressorExecutor()"