"""
Testes do PermissionValidator.

Audio Copilot IPP

M2.7 — Validators
"""

from __future__ import annotations

from src.action_engine.validators.permission_validator import PermissionValidator
from src.action_engine.validators.validation_result import ValidationResult


class FakeAction:
    """
    Action utilizada nos testes.
    """

    def __init__(self, permission: str | None = None) -> None:
        self.permission = permission


def test_create_permission_validator() -> None:
    """
    Deve criar um PermissionValidator.
    """
    validator = PermissionValidator()

    assert isinstance(validator, PermissionValidator)


def test_supports_returns_true() -> None:
    """
    Deve suportar qualquer Action.
    """
    validator = PermissionValidator()

    assert validator.supports(FakeAction()) is True


def test_validate_without_permissions() -> None:
    """
    Sem permissões configuradas toda Action é válida.
    """
    validator = PermissionValidator()

    result = validator.validate(FakeAction())

    assert isinstance(result, ValidationResult)
    assert result.success is True
    assert result.validator == "PermissionValidator"


def test_validate_allowed_permission() -> None:
    """
    Deve aceitar permissão autorizada.
    """
    validator = PermissionValidator(
        allowed_permissions={
            "operator",
            "admin",
        }
    )

    result = validator.validate(
        FakeAction(permission="operator")
    )

    assert result.success is True
    assert result.validator == "PermissionValidator"


def test_validate_denied_permission() -> None:
    """
    Deve rejeitar permissão não autorizada.
    """
    validator = PermissionValidator(
        allowed_permissions={
            "admin",
        }
    )

    result = validator.validate(
        FakeAction(permission="operator")
    )

    assert result.success is False
    assert result.validator == "PermissionValidator"
    assert "not allowed" in result.message


def test_validate_missing_permission() -> None:
    """
    Deve rejeitar Action sem permissão.
    """
    validator = PermissionValidator(
        allowed_permissions={
            "admin",
        }
    )

    result = validator.validate(FakeAction())

    assert result.success is False
    assert result.validator == "PermissionValidator"


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """
    validator = PermissionValidator(
        allowed_permissions={
            "admin",
            "operator",
        }
    )

    representation = repr(validator)

    assert "PermissionValidator" in representation
    assert "allowed_permissions=2" in representation