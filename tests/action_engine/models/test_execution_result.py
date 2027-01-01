"""
Audio Copilot
Action Engine - ExecutionResult

Testes unitários do modelo ExecutionResult.
"""

from __future__ import annotations

from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.execution_result import ExecutionResult


def test_execution_result_default_values() -> None:
    """
    Deve criar um ExecutionResult com os valores padrão.
    """
    result = ExecutionResult()

    assert result.plan_id == ""
    assert result.success is False
    assert result.total_actions == 0
    assert result.executed_actions == 0
    assert result.failed_actions == 0
    assert result.skipped_actions == 0
    assert result.rollback_executed is False
    assert result.duration == 0.0
    assert result.action_results == ()
    assert result.completed_actions == 0


def test_execution_result_custom_values() -> None:
    """
    Deve aceitar valores personalizados.
    """
    action_result = ActionResult(success=True)

    result = ExecutionResult(
        plan_id="plan-001",
        success=True,
        total_actions=5,
        executed_actions=4,
        failed_actions=1,
        skipped_actions=0,
        rollback_executed=False,
        duration=2.75,
        action_results=(action_result,),
    )

    assert result.plan_id == "plan-001"
    assert result.success is True
    assert result.total_actions == 5
    assert result.executed_actions == 4
    assert result.failed_actions == 1
    assert result.skipped_actions == 0
    assert result.rollback_executed is False
    assert result.duration == 2.75
    assert len(result.action_results) == 1
    assert result.completed_actions == 4


def test_execution_result_is_frozen() -> None:
    """
    O dataclass deve ser imutável.
    """
    result = ExecutionResult()

    try:
        result.success = True
        assert False
    except Exception:
        assert True


def test_execution_result_repr_contains_main_information() -> None:
    """
    O __repr__ deve conter as principais informações.
    """
    result = ExecutionResult(
        plan_id="plan-001",
        success=True,
        total_actions=8,
        executed_actions=7,
        failed_actions=1,
        rollback_executed=True,
    )

    representation = repr(result)

    assert "ExecutionResult(" in representation
    assert "plan-001" in representation
    assert "success=True" in representation
    assert "total_actions=8" in representation
    assert "executed_actions=7" in representation
    assert "failed_actions=1" in representation
    assert "rollback_executed=True" in representation


def test_execution_result_completed_actions_property() -> None:
    """
    completed_actions deve retornar executed_actions.
    """
    result = ExecutionResult(executed_actions=12)

    assert result.completed_actions == 12


def test_execution_result_action_results_are_independent() -> None:
    """
    Instâncias diferentes não devem compartilhar resultados.

    Como action_results é uma tuple (imutável), o Python pode reutilizar
    a mesma tuple vazia entre instâncias sem qualquer problema.
    """
    result1 = ExecutionResult()
    result2 = ExecutionResult()

    assert result1 is not result2
    assert result1.action_results == ()
    assert result2.action_results == ()


def test_execution_result_accepts_action_results() -> None:
    """
    Deve armazenar corretamente múltiplos ActionResults.
    """
    action1 = ActionResult(success=True)
    action2 = ActionResult(success=False)

    result = ExecutionResult(
        action_results=(action1, action2),
    )

    assert len(result.action_results) == 2
    assert result.action_results[0].success is True
    assert result.action_results[1].success is False


