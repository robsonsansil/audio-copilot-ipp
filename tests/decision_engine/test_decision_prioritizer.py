"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Testes da classe
DecisionPrioritizer.
"""

from decision_engine.decision_prioritizer import (
    DecisionPrioritizer,
)
from decision_engine.models.decision_plan import (
    DecisionPlan,
)


def test_prioritize_orders_plans() -> None:
    """
    Deve ordenar os
    planos por
    prioridade.
    """

    low = DecisionPlan(
        name="Baixa"
    )
    low.add_metadata(
        "priority",
        10,
    )

    medium = DecisionPlan(
        name="Média"
    )
    medium.add_metadata(
        "priority",
        50,
    )

    high = DecisionPlan(
        name="Alta"
    )
    high.add_metadata(
        "priority",
        100,
    )

    prioritizer = (
        DecisionPrioritizer()
    )

    plans = (
        prioritizer.prioritize(
            [
                medium,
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
        == "Média"
    )

    assert (
        plans[2].name
        == "Baixa"
    )


def test_highest_returns_first() -> None:
    """
    Deve retornar o
    plano de maior
    prioridade.
    """

    low = DecisionPlan()
    low.add_metadata(
        "priority",
        5,
    )

    high = DecisionPlan()
    high.add_metadata(
        "priority",
        50,
    )

    prioritizer = (
        DecisionPrioritizer()
    )

    assert (
        prioritizer.highest(
            [
                low,
                high,
            ]
        )
        is high
    )


def test_lowest_returns_last() -> None:
    """
    Deve retornar o
    plano de menor
    prioridade.
    """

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

    prioritizer = (
        DecisionPrioritizer()
    )

    assert (
        prioritizer.lowest(
            [
                high,
                low,
            ]
        )
        is low
    )


def test_highest_empty_list() -> None:
    """
    Deve retornar None
    quando não houver
    planos.
    """

    prioritizer = (
        DecisionPrioritizer()
    )

    assert (
        prioritizer.highest(
            []
        )
        is None
    )


def test_lowest_empty_list() -> None:
    """
    Deve retornar None
    quando não houver
    planos.
    """

    prioritizer = (
        DecisionPrioritizer()
    )

    assert (
        prioritizer.lowest(
            []
        )
        is None
    )


def test_is_empty() -> None:
    """
    Deve identificar
    lista vazia.
    """

    prioritizer = (
        DecisionPrioritizer()
    )

    assert (
        prioritizer.is_empty(
            []
        )
    )


def test_is_not_empty() -> None:
    """
    Deve identificar
    lista com planos.
    """

    prioritizer = (
        DecisionPrioritizer()
    )

    assert (
        not prioritizer.is_empty(
            [
                DecisionPlan()
            ]
        )
    )