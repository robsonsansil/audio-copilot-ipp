"""
Testes unitários do módulo audit_exception.py

M2.5 — Auditoria
"""

from __future__ import annotations

import pytest

from src.action_engine.audit.audit_exception import AuditError


def test_audit_error_inherits_exception():
    """AuditError deve herdar de Exception."""

    assert issubclass(AuditError, Exception)


def test_raise_audit_error():
    """AuditError deve poder ser lançada."""

    with pytest.raises(AuditError):
        raise AuditError()


def test_audit_error_message():
    """AuditError deve preservar a mensagem."""

    message = "Audit operation failed."

    with pytest.raises(AuditError) as exc:
        raise AuditError(message)

    assert str(exc.value) == message


def test_repr():
    """repr() deve conter o nome da exceção."""

    error = AuditError("Audit operation failed.")

    assert "AuditError" in repr(error)