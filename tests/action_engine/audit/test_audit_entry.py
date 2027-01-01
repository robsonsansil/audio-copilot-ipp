"""
Audio Copilot

M2.5 — Tests - AuditEntry

Testes unitários da estrutura AuditEntry.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.audit.audit_entry import AuditEntry


class TestAuditEntry:
    """
    Testes da classe AuditEntry.
    """

    def test_creates_audit_entry(self):
        """
        Deve criar corretamente um registro de auditoria.
        """
        entry = AuditEntry(
            action="GAIN",
            operator="Audio Copilot",
            source="Decision Engine",
            reason="Automatic feedback reduction",
            old_parameters={"gain": -3},
            new_parameters={"gain": -6},
            result="SUCCESS",
            duration=0.018,
        )

        assert entry.action == "GAIN"
        assert entry.operator == "Audio Copilot"
        assert entry.source == "Decision Engine"
        assert entry.reason == "Automatic feedback reduction"
        assert entry.old_parameters == {"gain": -3}
        assert entry.new_parameters == {"gain": -6}
        assert entry.result == "SUCCESS"
        assert entry.duration == 0.018
        assert isinstance(entry.id, str)
        assert entry.id != ""
        assert entry.created_at is not None

    def test_generates_unique_ids(self):
        """
        Cada registro deve possuir um identificador único.
        """
        entry1 = AuditEntry(
            action="GAIN",
            operator="A",
            source="Engine",
            reason="Test",
            old_parameters={},
            new_parameters={},
            result="SUCCESS",
            duration=0.01,
        )

        entry2 = AuditEntry(
            action="GAIN",
            operator="A",
            source="Engine",
            reason="Test",
            old_parameters={},
            new_parameters={},
            result="SUCCESS",
            duration=0.01,
        )

        assert entry1.id != entry2.id

    def test_repr(self):
        """
        A representação textual deve conter o nome da classe,
        o identificador e a Action.
        """
        entry = AuditEntry(
            action="MUTE",
            operator="Operator",
            source="Engine",
            reason="Test",
            old_parameters={},
            new_parameters={},
            result="SUCCESS",
            duration=0.05,
        )

        representation = repr(entry)

        assert "AuditEntry" in representation
        assert entry.id in representation
        assert "MUTE" in representation


