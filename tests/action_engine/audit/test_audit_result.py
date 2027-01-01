"""
Audio Copilot

M2.5 — Tests - AuditResult

Testes unitários da estrutura AuditResult.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.audit.audit_result import AuditResult


class TestAuditResult:
    """
    Testes da classe AuditResult.
    """

    def test_creates_success_result(self):
        """
        Deve criar corretamente um resultado de sucesso.
        """
        result = AuditResult(
            success=True,
            message="Audit entry created successfully.",
            audit_id="audit-001",
        )

        assert result.success is True
        assert result.message == "Audit entry created successfully."
        assert result.audit_id == "audit-001"

    def test_creates_failure_result(self):
        """
        Deve criar corretamente um resultado de falha.
        """
        result = AuditResult(
            success=False,
            message="Failed to create audit entry.",
            audit_id="",
        )

        assert result.success is False
        assert result.message == "Failed to create audit entry."
        assert result.audit_id == ""

    def test_repr(self):
        """
        A representação textual deve conter o nome da classe,
        o status e o identificador da auditoria.
        """
        result = AuditResult(
            success=True,
            message="OK",
            audit_id="audit-123",
        )

        representation = repr(result)

        assert "AuditResult" in representation
        assert "success=True" in representation
        assert "audit-123" in representation


