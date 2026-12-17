"""
Audio Copilot IPP
Action Engine - Audit

Testes unitários do AuditEntry.
"""

from __future__ import annotations

from datetime import datetime

from src.action_engine.audit.audit_entry import AuditEntry


def create_entry() -> AuditEntry:
    """Cria um AuditEntry para testes."""

    return AuditEntry(
        operator="admin",
        source="ActionAPI",
        reason="Aplicação de HPF",
        old_parameters={"hpf": False},
        new_parameters={"hpf": True},
        result="SUCCESS",
        duration=0.125,
    )


def test_create_audit_entry():
    """Deve criar um AuditEntry corretamente."""

    entry = create_entry()

    assert entry.operator == "admin"
    assert entry.source == "ActionAPI"
    assert entry.reason == "Aplicação de HPF"
    assert entry.old_parameters == {"hpf": False}
    assert entry.new_parameters == {"hpf": True}
    assert entry.result == "SUCCESS"
    assert entry.duration == 0.125


def test_timestamp_is_datetime():
    """timestamp deve ser um datetime."""

    entry = create_entry()

    assert isinstance(entry.timestamp, datetime)


def test_date_property():
    """date deve retornar uma string."""

    entry = create_entry()

    assert isinstance(entry.date, str)
    assert len(entry.date) == 10


def test_time_property():
    """time deve retornar uma string."""

    entry = create_entry()

    assert isinstance(entry.time, str)
    assert len(entry.time) == 8


def test_preserve_old_parameters():
    """Os parâmetros antigos devem ser preservados."""

    old = {"gain": -5}

    entry = AuditEntry(
        operator="admin",
        source="Executor",
        reason="Teste",
        old_parameters=old,
        new_parameters={},
        result="SUCCESS",
        duration=0.1,
    )

    assert entry.old_parameters is old


def test_preserve_new_parameters():
    """Os parâmetros novos devem ser preservados."""

    new = {"gain": 3}

    entry = AuditEntry(
        operator="admin",
        source="Executor",
        reason="Teste",
        old_parameters={},
        new_parameters=new,
        result="SUCCESS",
        duration=0.1,
    )

    assert entry.new_parameters is new


def test_repr():
    """repr() deve conter informações úteis."""

    entry = create_entry()

    representation = repr(entry)

    assert "AuditEntry" in representation
    assert "admin" in representation
    assert "ActionAPI" in representation
    assert "SUCCESS" in representation


def test_dataclass_is_frozen():
    """AuditEntry deve ser imutável."""

    entry = create_entry()

    try:
        entry.operator = "user"  # type: ignore[misc]
        modified = True
    except Exception:
        modified = False

    assert modified is False