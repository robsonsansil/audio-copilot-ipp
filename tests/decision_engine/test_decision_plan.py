"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Testes da classe
DecisionPlan.
"""

from decision_engine.models.decision_plan import (
    DecisionPlan,
)


def test_create_empty_plan() -> None:
    """
    Deve criar um
    plano vazio.
    """

    plan = DecisionPlan()

    assert plan.is_empty
    assert plan.total_actions == 0
    assert not plan.has_actions
    assert not plan.has_metadata


def test_add_action() -> None:
    """
    Deve adicionar
    uma ação.
    """

    plan = DecisionPlan()

    plan.add_action(
        "Aplicar notch -2 dB"
    )

    assert plan.has_actions
    assert plan.total_actions == 1
    assert (
        plan.actions[0]
        == "Aplicar notch -2 dB"
    )


def test_add_multiple_actions() -> None:
    """
    Deve adicionar
    múltiplas ações.
    """

    plan = DecisionPlan()

    plan.add_action(
        "Reduzir ganho"
    )

    plan.add_action(
        "Validar resultado"
    )

    assert (
        plan.total_actions
        == 2
    )


def test_metadata() -> None:
    """
    Deve armazenar
    metadados.
    """

    plan = DecisionPlan()

    plan.add_metadata(
        "rule",
        "feedback",
    )

    assert (
        plan.has_metadata
    )

    assert (
        plan.get_metadata(
            "rule"
        )
        == "feedback"
    )


def test_metadata_default_value() -> None:
    """
    Deve retornar
    valor padrão
    quando a chave
    não existir.
    """

    plan = DecisionPlan()

    assert (
        plan.get_metadata(
            "missing",
            "default",
        )
        == "default"
    )


def test_clear_plan() -> None:
    """
    Deve limpar
    completamente
    o plano.
    """

    plan = DecisionPlan(
        name="Feedback",
        description="Plano",
    )

    plan.add_action(
        "Reduzir ganho"
    )

    plan.add_metadata(
        "priority",
        1,
    )

    plan.clear()

    assert (
        plan.name
        == ""
    )

    assert (
        plan.description
        == ""
    )

    assert (
        plan.is_empty
    )

    assert (
        not plan.has_metadata
    )


def test_to_dict() -> None:
    """
    Deve converter
    para dicionário.
    """

    plan = DecisionPlan(
        name="Feedback",
        description="Plano de ação",
    )

    plan.add_action(
        "Aplicar notch"
    )

    plan.add_metadata(
        "priority",
        1,
    )

    data = (
        plan.to_dict()
    )

    assert (
        data["name"]
        == "Feedback"
    )

    assert (
        data["description"]
        == "Plano de ação"
    )

    assert (
        data["actions"]
        == [
            "Aplicar notch"
        ]
    )

    assert (
        data["metadata"][
            "priority"
        ]
        == 1
    )