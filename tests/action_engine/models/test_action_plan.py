"""
Audio Copilot
Action Engine - Tests - ActionPlan

M2.1 — Models
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from src.action_engine.models.action import Action
from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.models.action_type import ActionType


def test_action_plan_default_values() -> None:
    """
    Deve criar um ActionPlan com os valores padrão.
    """
    plan = ActionPlan()

    assert isinstance(plan.id, str)
    assert plan.decision_id is None
    assert plan.actions == ()
    assert plan.priority == 0
    assert plan.description == ""
    assert plan.author == "Decision Engine"
    assert plan.audit_enabled is True
    assert plan.total_actions == 0


def test_action_plan_custom_values() -> None:
    """
    Deve armazenar corretamente os valores informados.
    """
    action1 = Action(type=ActionType.GAIN, channel=1)
    action2 = Action(type=ActionType.MUTE, channel=2)

    plan = ActionPlan(
        decision_id="DEC-001",
        actions=(action1, action2),
        priority=10,
        description="Correção automática de microfonia",
        author="AI Supervisor",
        audit_enabled=False,
    )

    assert plan.decision_id == "DEC-001"
    assert plan.actions == (action1, action2)
    assert plan.priority == 10
    assert plan.description == "Correção automática de microfonia"
    assert plan.author == "AI Supervisor"
    assert plan.audit_enabled is False
    assert plan.total_actions == 2


def test_action_plan_generates_unique_ids() -> None:
    """
    Cada ActionPlan deve possuir um identificador único.
    """
    plan1 = ActionPlan()
    plan2 = ActionPlan()

    assert plan1.id != plan2.id


def test_action_plan_is_frozen() -> None:
    """
    O dataclass deve ser imutável.
    """
    plan = ActionPlan()

    with pytest.raises(FrozenInstanceError):
        plan.priority = 99


def test_action_plan_repr_contains_main_information() -> None:
    """
    O __repr__ deve conter as principais informações do plano.
    """
    action = Action(type=ActionType.GAIN)

    plan = ActionPlan(
        decision_id="DEC-100",
        actions=(action,),
        priority=5,
        author="Decision Engine",
    )

    representation = repr(plan)

    assert "ActionPlan(" in representation
    assert "DEC-100" in representation
    assert "actions=1" in representation
    assert "priority=5" in representation
    assert "Decision Engine" in representation


def test_action_plan_total_actions_property() -> None:
    """
    A propriedade total_actions deve refletir a quantidade de Actions.
    """
    actions = (
        Action(type=ActionType.GAIN),
        Action(type=ActionType.EQ),
        Action(type=ActionType.MUTE),
    )

    plan = ActionPlan(actions=actions)

    assert plan.total_actions == 3


def test_action_plan_instances_are_independent() -> None:
    """
    Instâncias diferentes devem possuir ActionPlans independentes.

    Como actions é uma tuple (imutável), o Python pode reutilizar a
    mesma tuple vazia entre instâncias sem qualquer problema.
    """
    plan1 = ActionPlan()
    plan2 = ActionPlan()

    assert plan1 is not plan2
    assert plan1.id != plan2.id
    assert plan1.actions == ()
    assert plan2.actions == ()


