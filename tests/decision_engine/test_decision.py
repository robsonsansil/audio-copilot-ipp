"""
Testes para decision.py
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from src.decision_engine.action import Action
from src.decision_engine.action_plan import ActionPlan
from src.decision_engine.decision import Decision
from src.decision_engine.decision_reason import DecisionReason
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


def test_decision_stores_values() -> None:
    """
    Deve armazenar corretamente os valores recebidos.
    """

    decision = create_decision()

    assert decision.action_plan.action is Action.MUTE
    assert decision.status is DecisionStatus.SUCCESS
    assert decision.confidence == 0.95


def test_success_property() -> None:
    """
    is_success deve refletir o status.
    """

    decision = create_decision()

    assert decision.is_success is True
    assert decision.is_failure is False


def test_failure_property() -> None:
    """
    is_failure deve refletir o status.
    """

    decision = Decision(
        action_plan=create_action_plan(),
        status=DecisionStatus.FAILURE,
        confidence=0.40,
    )

    assert decision.is_failure is True
    assert decision.is_success is False


def test_invalid_low_confidence() -> None:
    """
    Confidence menor que zero deve gerar erro.
    """

    with pytest.raises(ValueError):
        Decision(
            action_plan=create_action_plan(),
            status=DecisionStatus.SUCCESS,
            confidence=-0.01,
        )


def test_invalid_high_confidence() -> None:
    """
    Confidence maior que um deve gerar erro.
    """

    with pytest.raises(ValueError):
        Decision(
            action_plan=create_action_plan(),
            status=DecisionStatus.SUCCESS,
            confidence=1.01,
        )


def test_boundary_confidence_zero() -> None:
    """
    Confidence igual a zero é válido.
    """

    decision = Decision(
        action_plan=create_action_plan(),
        status=DecisionStatus.SUCCESS,
        confidence=0.0,
    )

    assert decision.confidence == 0.0


def test_boundary_confidence_one() -> None:
    """
    Confidence igual a um é válido.
    """

    decision = Decision(
        action_plan=create_action_plan(),
        status=DecisionStatus.SUCCESS,
        confidence=1.0,
    )

    assert decision.confidence == 1.0


def test_string_representation() -> None:
    """
    Verifica a representação textual.
    """

    decision = create_decision()

    assert str(decision) == (
        "Decision(action=MUTE, status=SUCCESS, confidence=0.95)"
    )


def test_decision_is_immutable() -> None:
    """
    Decision deve ser imutável.
    """

    decision = create_decision()

    with pytest.raises(FrozenInstanceError):
        decision.confidence = 0.10


def test_decision_is_hashable() -> None:
    """
    Decision deve ser hashable.
    """

    decision = create_decision()

    values = {decision}

    assert decision in values


def test_decision_equality() -> None:
    """
    Objetos equivalentes devem ser iguais.
    """

    d1 = create_decision()
    d2 = create_decision()

    assert d1 == d2


def test_decision_inequality() -> None:
    """
    Objetos diferentes não devem ser iguais.
    """

    d1 = create_decision()

    d2 = Decision(
        action_plan=ActionPlan(
            action=Action.UNMUTE,
            priority=Priority.low(),
            reason=create_reason(),
        ),
        status=DecisionStatus.FAILURE,
        confidence=0.20,
    )

    assert d1 != d2


