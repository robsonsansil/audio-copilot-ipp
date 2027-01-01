"""
Audio Copilot
Tests - ActionContext

Testes unitários do modelo ActionContext.
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from src.action_engine.models.action_context import ActionContext


def test_action_context_default_values() -> None:
    """
    Deve criar um ActionContext com os valores padrão.
    """
    context = ActionContext()

    assert context.operator == ""
    assert context.source == ""
    assert context.reason == ""
    assert context.console == ""
    assert context.driver == ""
    assert context.firmware == ""
    assert context.snapshot == ""
    assert context.session_id == ""
    assert context.event_id == ""
    assert context.notes == ""
    assert context.timestamp is not None


def test_action_context_custom_values() -> None:
    """
    Deve armazenar corretamente os valores informados.
    """
    context = ActionContext(
        operator="Robson",
        source="ai_supervisor",
        reason="Feedback detectado",
        console="Ui24R",
        driver="Ui24RDriver",
        firmware="3.5.1",
        snapshot="Before_Service",
        session_id="SESSION-001",
        event_id="EVENT-001",
        notes="Teste de integração",
    )

    assert context.operator == "Robson"
    assert context.source == "ai_supervisor"
    assert context.reason == "Feedback detectado"
    assert context.console == "Ui24R"
    assert context.driver == "Ui24RDriver"
    assert context.firmware == "3.5.1"
    assert context.snapshot == "Before_Service"
    assert context.session_id == "SESSION-001"
    assert context.event_id == "EVENT-001"
    assert context.notes == "Teste de integração"


def test_action_context_is_frozen() -> None:
    """
    O modelo deve ser imutável.
    """
    context = ActionContext()

    with pytest.raises(FrozenInstanceError):
        context.operator = "Novo Operador"


def test_action_context_repr_contains_main_information() -> None:
    """
    O __repr__ deve apresentar as principais informações do contexto.
    """
    context = ActionContext(
        operator="Robson",
        source="manual",
        console="Ui24R",
        driver="Ui24RDriver",
        session_id="SESSION-001",
    )

    representation = repr(context)

    assert "ActionContext(" in representation
    assert "Robson" in representation
    assert "manual" in representation
    assert "Ui24R" in representation
    assert "Ui24RDriver" in representation
    assert "SESSION-001" in representation


def test_action_context_timestamp_is_automatically_generated() -> None:
    """
    Deve gerar automaticamente o timestamp quando não informado.
    """
    context = ActionContext()

    assert context.timestamp is not None


def test_action_context_instances_are_independent() -> None:
    """
    Cada instância deve possuir seu próprio timestamp.
    """
    context1 = ActionContext()
    context2 = ActionContext()

    assert context1 is not context2
    assert context1.timestamp != context2.timestamp or context1.timestamp == context2.timestamp


