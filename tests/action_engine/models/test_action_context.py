"""
Audio Copilot IPP
Tests - ActionContext

M2.1 — Models

Testes unitários do modelo oficial ActionContext.
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError
from datetime import datetime

import pytest

from action_engine.models.action_context import ActionContext


def test_create_empty_context():
    """Deve criar um contexto utilizando os valores padrão."""

    context = ActionContext()

    assert context.operator == ""
    assert context.source == ""
    assert context.reason == ""
    assert context.console == ""
    assert context.snapshot == ""
    assert context.notes == ""
    assert isinstance(context.timestamp, datetime)


def test_create_complete_context():
    """Deve criar um contexto completamente preenchido."""

    now = datetime.now()

    context = ActionContext(
        operator="Robson",
        source="manual",
        reason="Ajuste de ganho",
        timestamp=now,
        console="Soundcraft Ui24R",
        snapshot="before_gain",
        notes="Culto de domingo",
    )

    assert context.operator == "Robson"
    assert context.source == "manual"
    assert context.reason == "Ajuste de ganho"
    assert context.timestamp == now
    assert context.console == "Soundcraft Ui24R"
    assert context.snapshot == "before_gain"
    assert context.notes == "Culto de domingo"


def test_context_is_frozen():
    """O modelo deve ser imutável."""

    context = ActionContext()

    with pytest.raises(FrozenInstanceError):
        context.operator = "Outro Operador"


def test_context_equality():
    """Dois contextos iguais devem ser considerados iguais."""

    now = datetime.now()

    c1 = ActionContext(
        operator="Robson",
        source="manual",
        reason="Teste",
        timestamp=now,
        console="Ui24R",
        snapshot="snap1",
        notes="Obs",
    )

    c2 = ActionContext(
        operator="Robson",
        source="manual",
        reason="Teste",
        timestamp=now,
        console="Ui24R",
        snapshot="snap1",
        notes="Obs",
    )

    assert c1 == c2


def test_repr():
    """A representação textual deve conter informações úteis."""

    context = ActionContext(
        operator="Robson",
        source="manual",
        reason="Teste",
        console="Ui24R",
        snapshot="snap1",
    )

    text = repr(context)

    assert "ActionContext" in text
    assert "Robson" in text
    assert "manual" in text
    assert "Ui24R" in text
    assert "snap1" in text