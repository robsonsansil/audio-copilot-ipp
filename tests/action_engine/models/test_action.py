"""
Audio Copilot
Tests - Action Engine - Action

M2.1 — Models

Testes unitários do modelo Action.
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from src.action_engine.models.action import Action
from src.action_engine.models.action_context import ActionContext
from src.action_engine.models.action_status import ActionStatus
from src.action_engine.models.action_type import ActionType


def test_action_default_values() -> None:
    """
    Deve criar uma Action utilizando todos os valores padrão.
    """
    action = Action()

    assert action.id
    assert action.plan_id is None
    assert action.type is ActionType.GAIN
    assert action.channel == 0
    assert action.parameters == {}
    assert isinstance(action.context, ActionContext)
    assert action.priority == 0
    assert action.order == 0
    assert action.rollback_allowed is False
    assert action.audit_enabled is True
    assert action.status is ActionStatus.PENDING


def test_action_custom_values() -> None:
    """
    Deve armazenar corretamente todos os valores informados.
    """
    context = ActionContext()

    action = Action(
        plan_id="plan-001",
        type=ActionType.MUTE,
        channel=12,
        parameters={"mute": True},
        context=context,
        priority=5,
        order=2,
        rollback_allowed=True,
        audit_enabled=False,
        status=ActionStatus.RUNNING,
    )

    assert action.plan_id == "plan-001"
    assert action.type is ActionType.MUTE
    assert action.channel == 12
    assert action.parameters == {"mute": True}
    assert action.context is context
    assert action.priority == 5
    assert action.order == 2
    assert action.rollback_allowed is True
    assert action.audit_enabled is False
    assert action.status is ActionStatus.RUNNING


def test_action_generates_unique_ids() -> None:
    """
    Cada Action deve possuir um identificador único.
    """
    action1 = Action()
    action2 = Action()

    assert action1.id != action2.id


def test_action_is_frozen() -> None:
    """
    A Action deve ser imutável.
    """
    action = Action()

    with pytest.raises(FrozenInstanceError):
        action.channel = 10


def test_action_repr_contains_main_information() -> None:
    """
    O __repr__ deve conter as principais informações da Action.
    """
    action = Action(
        plan_id="plan-001",
        type=ActionType.EQ,
        channel=5,
        priority=3,
        order=1,
        status=ActionStatus.QUEUED,
    )

    representation = repr(action)

    assert "Action(" in representation
    assert "plan-001" in representation
    assert "EQ" in representation
    assert "channel=5" in representation
    assert "priority=3" in representation
    assert "order=1" in representation
    assert "QUEUED" in representation


def test_action_parameters_are_independent() -> None:
    """
    Cada Action deve possuir seu próprio dicionário de parâmetros.
    """
    action1 = Action()
    action2 = Action()

    action1.parameters["gain"] = -3

    assert action1.parameters == {"gain": -3}
    assert action2.parameters == {}


def test_action_context_is_independent() -> None:
    """
    Cada Action deve possuir sua própria instância de ActionContext.
    """
    action1 = Action()
    action2 = Action()

    assert action1.context is not action2.context


