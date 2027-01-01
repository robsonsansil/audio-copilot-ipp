"""
Audio Copilot

M2.5 — AuditManager

Testes do gerenciador de auditorias.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.action_engine.audit.audit_entry import AuditEntry
from src.action_engine.audit.audit_exception import (
    InvalidAuditEntryError,
)
from src.action_engine.audit.audit_manager import AuditManager


class TestAuditManager:
    """
    Testes do AuditManager.
    """

    def test_record_returns_success_result(self):
        """
        Deve registrar uma auditoria com sucesso.
        """
        manager = AuditManager()

        entry = AuditEntry(
            action="SET_GAIN",
            operator="Audio Copilot",
            source="Decision Engine",
            reason="Automatic adjustment",
            old_parameters={"gain": 0.0},
            new_parameters={"gain": -3.0},
            result="SUCCESS",
            duration=0.012,
        )

        result = manager.record(entry)

        assert result.success is True
        assert (
            result.message
            == "Audit registered successfully."
        )
        assert result.audit_id == "audit-001"

    def test_record_none_raises_invalid_audit_entry_error(self):
        """
        Deve lançar InvalidAuditEntryError quando o registro
        informado for inexistente.
        """
        manager = AuditManager()

        with pytest.raises(InvalidAuditEntryError):
            manager.record(None)

    def test_repr(self):
        """
        Deve retornar a representação textual correta.
        """
        manager = AuditManager()

        assert repr(manager) == "AuditManager()"


