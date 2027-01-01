"""
Testes para decision_result.py
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from src.decision_engine.action import Action
from src.decision_engine.action_plan import ActionPlan
from src.decision_engine.decision import Decision
from src.decision_engine.decision_reason import DecisionReason
from src.decision_engine.decision_result import DecisionResult
from src.decision_engine.decision_status import DecisionStatus
from src.decision_engine.priority import Priority


def create_reason() -> DecisionReason:
    """
    Cria uma justificativa simples.
    """
    return DecisionReason(
        title="Teste",
        description="Justificativa de teste.",
    )


def create_action_plan() -> ActionPlan:
    """
    Cria um ActionPlan válido.
    """
    return ActionPlan(
        action=Action.MUTE,
        priority=Priority.high(),
        reason=create_reason(),
    )


def create_decision() -> Decision:
    """
    Cria uma Decision válida.
    """
    return Decision(
        action_plan=create_action_plan(),
        status=DecisionStatus.SUCCESS,
        confidence=0.95,
    )


def create_result() -> DecisionResult:
    """
    Cria um DecisionResult válido.
    """
    return DecisionResult(
        decision=create_decision(),
    )


def test_decision_result_stores_values() -> None:
    """
    Deve armazenar corretamente os valores.
    """

    result = create_result()

    assert result.decision == create_decision()


def test_action_plan_property() -> None:
    """
    Deve retornar o ActionPlan da decisão.
    """

    result = create_result()

    assert result.action_plan == create_action_plan()


def test_status_property() -> None:
    """
    Deve retornar o status da decisão.
    """

    result = create_result()

    assert result.status is DecisionStatus.SUCCESS


def test_confidence_property() -> None:
    """
    Deve retornar o índice de confiança.
    """

    result = create_result()

    assert result.confidence == 0.95


def test_is_success_property() -> None:
    """
    Deve indicar sucesso quando apropriado.
    """

    result = create_result()

    assert result.is_success is True
    assert result.is_failure is False


def test_is_failure_property() -> None:
    """
    Deve indicar falha quando apropriado.
    """

    result = DecisionResult(
        decision=Decision(
            action_plan=create_action_plan(),
            status=DecisionStatus.FAILURE,
            confidence=0.20,
        )
    )

    assert result.is_failure is True
    assert result.is_success is False


def test_string_representation() -> None:
    """
    Verifica a representação textual.
    """

    result = create_result()

    assert str(result) == (
        "DecisionResult("
        "action=MUTE, "
        "status=SUCCESS, "
        "confidence=0.95)"
    )


def test_decision_result_is_immutable() -> None:
    """
    DecisionResult deve ser imutável.
    """

    result = create_result()

    with pytest.raises(FrozenInstanceError):
        result.decision = create_decision()


def test_decision_result_is_hashable() -> None:
    """
    DecisionResult deve ser hashable.
    """

    result = create_result()

    values = {result}

    assert result in values


def test_decision_result_equality() -> None:
    """
    Objetos equivalentes devem ser iguais.
    """

    r1 = create_result()
    r2 = create_result()

    assert r1 == r2


def test_decision_result_inequality() -> None:
    """
    Objetos diferentes não devem ser iguais.
    """

    r1 = create_result()

    r2 = DecisionResult(
        decision=Decision(
            action_plan=ActionPlan(
                action=Action.UNMUTE,
                priority=Priority.low(),
                reason=create_reason(),
            ),
            status=DecisionStatus.FAILURE,
            confidence=0.20,
        )
    )

    assert r1 != r2


