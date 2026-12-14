"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Testes da classe
DecisionAPI.
"""

from decision_engine.decision_api import (
    DecisionAPI,
)
from decision_engine.models.decision_context import (
    DecisionContext,
)
from decision_engine.models.decision_plan import (
    DecisionPlan,
)


def test_execute_returns_plan() -> None:
    """
    Deve executar o
    Decision Engine e
    retornar um plano.
    """

    api = (
        DecisionAPI()
    )

    context = (
        DecisionContext()
    )

    plan = (
        api.execute(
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

    api = (
        DecisionAPI()
    )

    plan = (
        DecisionPlan(
            name="Plano",
            description=(
                "Descrição"
            ),
        )
    )

    plan.add_action(
        "Executar ação"
    )

    assert (
        api.validate(
            plan
        )
        is True
    )


def test_validate_invalid_plan() -> None:
    """
    Deve detectar
    plano inválido.
    """

    api = (
        DecisionAPI()
    )

    plan = (
        DecisionPlan()
    )

    assert (
        api.validate(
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

    api = (
        DecisionAPI()
    )

    low = (
        DecisionPlan(
            name="Baixa"
        )
    )

    low.add_metadata(
        "priority",
        10,
    )

    high = (
        DecisionPlan(
            name="Alta"
        )
    )

    high.add_metadata(
        "priority",
        100,
    )

    plans = (
        api.prioritize(
            [
                low,
                high,
            ]
        )
    )

    assert (
        plans[0]
        is high
    )

    assert (
        plans[1]
        is low
    )


def test_highest_priority() -> None:
    """
    Deve retornar o
    plano de maior
    prioridade.
    """

    api = (
        DecisionAPI()
    )

    low = (
        DecisionPlan()
    )

    low.add_metadata(
        "priority",
        5,
    )

    high = (
        DecisionPlan()
    )

    high.add_metadata(
        "priority",
        50,
    )

    assert (
        api.highest_priority(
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

    api = (
        DecisionAPI()
    )

    low = (
        DecisionPlan()
    )

    low.add_metadata(
        "priority",
        5,
    )

    high = (
        DecisionPlan()
    )

    high.add_metadata(
        "priority",
        50,
    )

    assert (
        api.lowest_priority(
            [
                low,
                high,
            ]
        )
        is low
    )


def test_empty_priority_list() -> None:
    """
    Deve retornar None
    quando a lista
    estiver vazia.
    """

    api = (
        DecisionAPI()
    )

    assert (
        api.highest_priority(
            []
        )
        is None
    )

    assert (
        api.lowest_priority(
            []
        )
        is None
    )