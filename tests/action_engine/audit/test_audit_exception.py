"""
Audio Copilot

M2.5 — Audit Exceptions

Testes das exceções oficiais utilizadas pelo Audit Engine.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.action_engine.audit.audit_exception import (
    AuditError,
    AuditRegistrationError,
    InvalidAuditEntryError,
)


class TestAuditError:
    """
    Testes da exceção base AuditError.
    """

    def test_inherits_from_exception(self):
        """
        Deve herdar de Exception.
        """
        assert issubclass(AuditError, Exception)

    def test_can_be_raised(self):
        """
        Deve permitir lançamento da exceção.
        """
        with pytest.raises(AuditError):
            raise AuditError("Audit failed.")


class TestInvalidAuditEntryError:
    """
    Testes da exceção InvalidAuditEntryError.
    """

    def test_inherits_from_audit_error(self):
        """
        Deve herdar de AuditError.
        """
        assert issubclass(
            InvalidAuditEntryError,
            AuditError,
        )

    def test_can_be_raised(self):
        """
        Deve permitir lançamento da exceção.
        """
        with pytest.raises(InvalidAuditEntryError):
            raise InvalidAuditEntryError(
                "Invalid audit entry."
            )


class TestAuditRegistrationError:
    """
    Testes da exceção AuditRegistrationError.
    """

    def test_inherits_from_audit_error(self):
        """
        Deve herdar de AuditError.
        """
        assert issubclass(
            AuditRegistrationError,
            AuditError,
        )

    def test_can_be_raised(self):
        """
        Deve permitir lançamento da exceção.
        """
        with pytest.raises(AuditRegistrationError):
            raise AuditRegistrationError(
                "Audit registration failed."
            )


