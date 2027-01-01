"""
Testes para decision_report.py
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError
from datetime import datetime

import pytest

from src.decision_engine.action import Action
from src.decision_engine.action_plan import ActionPlan
from src.decision_engine.decision import Decision
from src.decision_engine.decision_reason import DecisionReason
from src.decision_engine.decision_report import DecisionReport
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


def create_report() -> DecisionReport:
    """
    Cria um DecisionReport válido.
    """
    return DecisionReport(
        decision=create_decision(),
        created_at=datetime(
            2026,
            1,
            1,
            12,
            0,
            0,
        ),
    )


def test_report_stores_values() -> None:
    """
    Deve armazenar corretamente os valores.
    """

    report = create_report()

    assert report.decision == create_decision()
    assert report.created_at == datetime(
        2026,
        1,
        1,
        12,
        0,
        0,
    )


def test_action_property() -> None:
    """
    Deve retornar a ação da decisão.
    """

    report = create_report()

    assert report.action is Action.MUTE


def test_priority_property() -> None:
    """
    Deve retornar a prioridade da decisão.
    """

    report = create_report()

    assert report.priority == Priority.high()


def test_status_property() -> None:
    """
    Deve retornar o status da decisão.
    """

    report = create_report()

    assert report.status is DecisionStatus.SUCCESS


def test_confidence_property() -> None:
    """
    Deve retornar o índice de confiança.
    """

    report = create_report()

    assert report.confidence == 0.95


def test_reason_property() -> None:
    """
    Deve retornar a justificativa.
    """

    report = create_report()

    assert report.reason == create_reason()


def test_string_representation() -> None:
    """
    Verifica a representação textual.
    """

    report = create_report()

    assert str(report) == (
        "DecisionReport("
        "action=MUTE, "
        "status=SUCCESS, "
        "confidence=0.95, "
        "created_at=2026-01-01T12:00:00)"
    )


def test_report_is_immutable() -> None:
    """
    DecisionReport deve ser imutável.
    """

    report = create_report()

    with pytest.raises(FrozenInstanceError):
        report.created_at = datetime.now()


def test_report_is_hashable() -> None:
    """
    DecisionReport deve ser hashable.
    """

    report = create_report()

    values = {report}

    assert report in values


def test_report_equality() -> None:
    """
    Objetos equivalentes devem ser iguais.
    """

    r1 = create_report()
    r2 = create_report()

    assert r1 == r2


def test_report_inequality() -> None:
    """
    Objetos diferentes não devem ser iguais.
    """

    r1 = create_report()

    r2 = DecisionReport(
        decision=Decision(
            action_plan=ActionPlan(
                action=Action.UNMUTE,
                priority=Priority.low(),
                reason=create_reason(),
            ),
            status=DecisionStatus.FAILURE,
            confidence=0.20,
        ),
        created_at=datetime(
            2026,
            1,
            2,
            8,
            30,
            0,
        ),
    )

    assert r1 != r2


