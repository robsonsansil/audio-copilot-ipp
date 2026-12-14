"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Testes da classe
DecisionEngine.
"""

from decision_engine.decision_engine import (
    DecisionEngine,
)
from decision_engine.models.decision_context import (
    DecisionContext,
)
from decision_engine.models.decision_plan import (
    DecisionPlan,
)


def _valid_plan() -> DecisionPlan:
    """
    Cria um plano
    válido para os
    testes.
    """

    plan = DecisionPlan(
        name="Feedback",
        description="Plano de ação.",
    )

    plan.add_action(
        "Aplicar notch -2 dB"
    )

    return plan


def test_run_returns_decision_plan() -> None:
    """
    Deve executar o
    fluxo completo e
    retornar um
    DecisionPlan.
    """

    engine = (
        DecisionEngine()
    )

    context = (
        DecisionContext()
    )

    plan = (
        engine.run(
            context
        )
    )

    assert isinstance(
        plan,
        DecisionPlan,
    )


def test_validate_valid_plan() -> None:
    """
    Deve validar um
    plano válido.
    """

    engine = (
        DecisionEngine()
    )

    assert (
        engine.validate(
            _valid_plan()
        )
        is True
    )


def test_validate_invalid_plan() -> None:
    """
    Deve detectar
    plano inválido.
    """

    engine = (
        DecisionEngine()
    )

    plan = (
        DecisionPlan()
    )

    assert (
        engine.validate(
            plan
        )
        is False
    )


def test_prioritize() -> None:
    """
    Deve ordenar os
    planos pela
    prioridade.
    """

    engine = (
        DecisionEngine()
    )

    low = DecisionPlan(
        name="Baixa"
    )

    low.add_action(
        "Ação"
    )

    low.add_metadata(
        "priority",
        10,
    )

    high = DecisionPlan(
        name="Alta"
    )

    high.add_action(
        "Ação"
    )

    high.add_metadata(
        "priority",
        100,
    )

    plans = (
        engine.prioritize(
            [
                low,
                high,
            ]
        )
    )

    assert (
        plans[0].name
        == "Alta"
    )

    assert (
        plans[1].name
        == "Baixa"
    )


def test_highest_priority() -> None:
    """
    Deve retornar o
    plano de maior
    prioridade.
    """

    engine = (
        DecisionEngine()
    )

    low = DecisionPlan()

    low.add_metadata(
        "priority",
        1,
    )

    high = DecisionPlan()

    high.add_metadata(
        "priority",
        100,
    )

    assert (
        engine.highest_priority(
            [
                low,
                high,
            ]
        )
        is high
    )


def test_lowest_priority() -> None:
    """
    Deve retornar o
    plano de menor
    prioridade.
    """

    engine = (
        DecisionEngine()
    )

    low = DecisionPlan()

    low.add_metadata(
        "priority",
        1,
    )

    high = DecisionPlan()

    high.add_metadata(
        "priority",
        100,
    )

    assert (
        engine.lowest_priority(
            [
                high,
                low,
            ]
        )
        is low
    )


def test_empty_priority_list() -> None:
    """
    Deve retornar
    None quando a
    lista estiver
    vazia.
    """

    engine = (
        DecisionEngine()
    )

    assert (
        engine.highest_priority(
            []
        )
        is None
    )

    assert (
        engine.lowest_priority(
            []
        )
        is None
    )