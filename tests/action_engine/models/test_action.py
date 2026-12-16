"""
Audio Copilot IPP
Tests - Action

M2.1 — Models

Testes unitários do modelo oficial Action.
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from src.action_engine.models.action import Action
from src.action_engine.models.action_context import ActionContext
from src.action_engine.models.action_status import ActionStatus
from src.action_engine.models.action_type import ActionType


def test_create_default_action():
    """Deve criar uma Action utilizando os valores padrão."""

    action = Action()

    assert isinstance(action.id, str)
    assert action.id != ""

    assert action.type is ActionType.GAIN
    assert action.channel == 0
    assert action.parameters == {}
    assert isinstance(action.context, ActionContext)
    assert action.priority == 0
    assert action.status is ActionStatus.PENDING


def test_create_complete_action():
    """Deve criar uma Action completamente preenchida."""

    context = ActionContext(
        operator="Robson",
        source="manual",
        reason="Ajuste do HPF",
        console="Soundcraft Ui24R",
        snapshot="before_hpf",
        notes="Culto de domingo",
    )

    action = Action(
        id="action-001",
        type=ActionType.HPF,
        channel=5,
        parameters={
            "frequency": 100,
            "slope": 12,
        },
        context=context,
        priority=10,
        status=ActionStatus.QUEUED,
    )

    assert action.id == "action-001"
    assert action.type is ActionType.HPF
    assert action.channel == 5

    assert action.parameters == {
        "frequency": 100,
        "slope": 12,
    }

    assert action.context is context
    assert action.priority == 10
    assert action.status is ActionStatus.QUEUED


def test_action_is_frozen():
    """O modelo deve ser imutável."""

    action = Action()

    with pytest.raises(FrozenInstanceError):
        action.channel = 10


def test_action_equality():
    """Duas Actions iguais devem ser consideradas iguais."""

    context = ActionContext(
        operator="Robson",
        source="manual",
        reason="Teste",
    )

    action1 = Action(
        id="id-001",
        type=ActionType.EQ,
        channel=3,
        parameters={"gain": 2.5},
        context=context,
        priority=1,
        status=ActionStatus.PENDING,
    )

    action2 = Action(
        id="id-001",
        type=ActionType.EQ,
        channel=3,
        parameters={"gain": 2.5},
        context=context,
        priority=1,
        status=ActionStatus.PENDING,
    )

    assert action1 == action2


def test_action_has_unique_default_ids():
    """Actions criadas automaticamente devem possuir IDs diferentes."""

    action1 = Action()
    action2 = Action()

    assert action1.id != action2.id


def test_repr():
    """A representação textual deve conter informações úteis."""

    action = Action(
        id="action-123",
        type=ActionType.MUTE,
        channel=12,
        priority=5,
        status=ActionStatus.RUNNING,
    )

    text = repr(action)

    assert "Action" in text
    assert "action-123" in text
    assert "MUTE" in text
    assert "12" in text
    assert "5" in text
    assert "RUNNING" in text