"""
Audio Copilot IPP
Action Engine - Audit

Testes unitários do AuditManager.
"""

from __future__ import annotations

import pytest

from src.action_engine.audit.audit_entry import AuditEntry
from src.action_engine.audit.audit_exception import AuditError
from src.action_engine.audit.audit_manager import AuditManager


def create_entry(index: int = 1) -> AuditEntry:
    """Cria um AuditEntry para testes."""

    return AuditEntry(
        operator=f"operator_{index}",
        source="ActionAPI",
        reason=f"Reason {index}",
        old_parameters={"gain": index},
        new_parameters={"gain": index + 1},
        result="SUCCESS",
        duration=0.125,
    )


def test_create_manager():
    """Deve criar um AuditManager vazio."""

    manager = AuditManager()

    assert manager.size() == 0
    assert manager.history() == []


def test_record_entry():
    """Deve registrar uma auditoria."""

    manager = AuditManager()
    entry = create_entry()

    manager.record(entry)

    assert manager.size() == 1
    assert manager.history()[0] is entry


def test_record_multiple_entries():
    """Deve registrar múltiplas auditorias."""

    manager = AuditManager()

    e1 = create_entry(1)
    e2 = create_entry(2)
    e3 = create_entry(3)

    manager.record(e1)
    manager.record(e2)
    manager.record(e3)

    assert manager.size() == 3


def test_history_preserves_order():
    """O histórico deve preservar a ordem de inserção."""

    manager = AuditManager()

    e1 = create_entry(1)
    e2 = create_entry(2)
    e3 = create_entry(3)

    manager.record(e1)
    manager.record(e2)
    manager.record(e3)

    history = manager.history()

    assert history == [e1, e2, e3]


def test_history_preserves_references():
    """As referências dos objetos devem ser preservadas."""

    manager = AuditManager()

    entry = create_entry()

    manager.record(entry)

    assert manager.history()[0] is entry


def test_history_returns_copy():
    """history() deve retornar uma nova lista."""

    manager = AuditManager()

    entry = create_entry()

    manager.record(entry)

    history = manager.history()
    history.clear()

    assert manager.size() == 1
    assert len(manager.history()) == 1


def test_clear():
    """clear() deve remover todo o histórico."""

    manager = AuditManager()

    manager.record(create_entry(1))
    manager.record(create_entry(2))

    manager.clear()

    assert manager.size() == 0
    assert manager.history() == []


def test_size():
    """size() deve retornar a quantidade correta."""

    manager = AuditManager()

    assert manager.size() == 0

    manager.record(create_entry())

    assert manager.size() == 1


def test_record_invalid_entry():
    """Deve lançar AuditError para objeto inválido."""

    manager = AuditManager()

    with pytest.raises(AuditError):
        manager.record("invalid")  # type: ignore[arg-type]


def test_repr():
    """repr() deve conter informações úteis."""

    manager = AuditManager()

    representation = repr(manager)

    assert "AuditManager" in representation
    assert "size=0" in representation