"""
Testes para action_plan.py
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from src.decision_engine.action import Action
from src.decision_engine.action_plan import ActionPlan
from src.decision_engine.decision_reason import DecisionReason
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
    Cria um ActionPlan para os testes.
    """

    return ActionPlan(
        action=Action.MUTE,
        priority=Priority.medium(),
        reason=create_reason(),
    )


def test_action_plan_stores_values() -> None:
    """
    Verifica se os valores são armazenados corretamente.
    """

    plan = create_action_plan()

    assert plan.action is Action.MUTE
    assert plan.priority == Priority.medium()
    assert plan.reason == create_reason()
    assert plan.parameters == {}


def test_has_parameters_false() -> None:
    """
    Um ActionPlan recém-criado não possui parâmetros.
    """

    plan = create_action_plan()

    assert not plan.has_parameters


def test_has_parameters_true() -> None:
    """
    Deve indicar quando existem parâmetros.
    """

    plan = create_action_plan().add_parameter("gain", 6)

    assert plan.has_parameters


def test_get_parameter_existing() -> None:
    """
    Recupera um parâmetro existente.
    """

    plan = (
        create_action_plan()
        .add_parameter("gain", 6)
        .add_parameter("channel", 3)
    )

    assert plan.get_parameter("gain") == 6
    assert plan.get_parameter("channel") == 3


def test_get_parameter_default() -> None:
    """
    Deve retornar o valor padrão quando o parâmetro não existir.
    """

    plan = create_action_plan()

    assert plan.get_parameter("missing") is None
    assert plan.get_parameter("missing", 123) == 123


def test_add_parameter_returns_new_instance() -> None:
    """
    add_parameter() deve retornar uma nova instância.
    """

    plan = create_action_plan()

    new_plan = plan.add_parameter("gain", 6)

    assert new_plan is not plan
    assert not plan.has_parameters
    assert new_plan.has_parameters
    assert new_plan.get_parameter("gain") == 6


def test_action_plan_is_immutable() -> None:
    """
    ActionPlan deve ser imutável.
    """

    plan = create_action_plan()

    with pytest.raises(FrozenInstanceError):
        plan.action = Action.UNMUTE


def test_action_plan_is_hashable() -> None:
    """
    ActionPlan deve ser hashable.
    """

    values = {
        create_action_plan(),
        create_action_plan().add_parameter("gain", 6),
    }

    assert len(values) == 2


def test_string_without_parameters() -> None:
    """
    Conversão para string sem parâmetros.
    """

    plan = create_action_plan()

    expected = (
        f"{Action.MUTE.value} "
        f"(priority={Priority.medium()})"
    )

    assert str(plan) == expected


def test_string_with_parameters() -> None:
    """
    Conversão para string com parâmetros.
    """

    plan = (
        create_action_plan()
        .add_parameter("gain", 6)
    )

    expected = (
        f"{Action.MUTE.value} "
        f"(priority={Priority.medium()}, "
        f"parameters={{'gain': 6}})"
    )

    assert str(plan) == expected


def test_action_plan_equality() -> None:
    """
    Objetos iguais devem ser considerados iguais.
    """

    plan1 = create_action_plan()
    plan2 = create_action_plan()

    assert plan1 == plan2


def test_action_plan_inequality() -> None:
    """
    Objetos diferentes não devem ser iguais.
    """

    plan1 = create_action_plan()

    plan2 = create_action_plan().add_parameter(
        "gain",
        6,
    )

    assert plan1 != plan2


