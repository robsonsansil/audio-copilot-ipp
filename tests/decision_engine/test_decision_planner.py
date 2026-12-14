"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Testes da classe
DecisionPlanner.
"""

from decision_engine.decision_planner import (
    DecisionPlanner,
)
from decision_engine.models.decision_plan import (
    DecisionPlan,
)


def test_build_returns_same_plan() -> None:
    """
    Deve retornar o
    próprio plano.
    """

    planner = (
        DecisionPlanner()
    )

    plan = DecisionPlan(
        name="Feedback",
    )

    result = (
        planner.build(
            plan
        )
    )

    assert (
        result
        is plan
    )


def test_is_ready_true() -> None:
    """
    Deve indicar que
    o plano está
    pronto.
    """

    planner = (
        DecisionPlanner()
    )

    plan = DecisionPlan()

    plan.add_action(
        "Aplicar notch"
    )

    assert (
        planner.is_ready(
            plan
        )
    )


def test_is_ready_false() -> None:
    """
    Deve indicar que
    o plano não está
    pronto.
    """

    planner = (
        DecisionPlanner()
    )

    plan = DecisionPlan()

    assert (
        not planner.is_ready(
            plan
        )
    )


def test_total_actions() -> None:
    """
    Deve retornar a
    quantidade de
    ações.
    """

    planner = (
        DecisionPlanner()
    )

    plan = DecisionPlan()

    plan.add_action(
        "Ação 1"
    )

    plan.add_action(
        "Ação 2"
    )

    assert (
        planner.total_actions(
            plan
        )
        == 2
    )


def test_clear() -> None:
    """
    Deve limpar o
    plano.
    """

    planner = (
        DecisionPlanner()
    )

    plan = DecisionPlan()

    plan.add_action(
        "Ação"
    )

    planner.clear(
        plan
    )

    assert (
        plan.is_empty
    )


def test_clone() -> None:
    """
    Deve criar uma
    cópia do plano.
    """

    planner = (
        DecisionPlanner()
    )

    plan = DecisionPlan(
        name="Plano",
        description=(
            "Descrição"
        ),
    )

    plan.add_action(
        "Ação 1"
    )

    plan.add_action(
        "Ação 2"
    )

    plan.add_metadata(
        "priority",
        100,
    )

    clone = (
        planner.clone(
            plan
        )
    )

    assert (
        clone
        is not plan
    )

    assert (
        clone.name
        == plan.name
    )

    assert (
        clone.description
        == plan.description
    )

    assert (
        clone.actions
        == plan.actions
    )

    assert (
        clone.metadata
        == plan.metadata
    )


def test_clone_is_independent() -> None:
    """
    A cópia deve ser
    independente do
    original.
    """

    planner = (
        DecisionPlanner()
    )

    original = (
        DecisionPlan(
            name="Plano"
        )
    )

    original.add_action(
        "Ação 1"
    )

    copy = (
        planner.clone(
            original
        )
    )

    copy.add_action(
        "Ação 2"
    )

    assert (
        original.total_actions
        == 1
    )

    assert (
        copy.total_actions
        == 2
    )