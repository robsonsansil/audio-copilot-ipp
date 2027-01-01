"""
Audio Copilot
Action Engine - PermissionValidator

M2.7 — Validators

Testes unitários do PermissionValidator.

Valida o comportamento do Validator responsável por verificar se um
ActionPlan possui permissão para execução.

Este módulo verifica exclusivamente o comportamento do Validator,
sem envolver o ValidatorManager ou o Safety Engine.
"""

from __future__ import annotations

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.permission_validator import (
    PermissionValidator,
)
from src.action_engine.validators.validation_result import ValidationResult


class PlanWithPermission(ActionPlan):
    """
    ActionPlan utilizado para testes contendo o atributo permission.
    """

    @property
    def permission(self) -> str:
        return self._permission

    def __init__(self, permission: str) -> None:
        super().__init__()
        object.__setattr__(self, "_permission", permission)


def test_supports_returns_true() -> None:
    """
    O PermissionValidator suporta qualquer ActionPlan.
    """
    validator = PermissionValidator()

    assert validator.supports(ActionPlan()) is True


def test_validate_without_configured_permissions() -> None:
    """
    Quando nenhuma permissão é configurada, toda validação deve ser
    aprovada.
    """
    validator = PermissionValidator()

    result = validator.validate(ActionPlan())

    assert isinstance(result, ValidationResult)
    assert result.success is True
    assert result.validator == "PermissionValidator"
    assert result.code == "PERMISSION_OK"
    assert result.severity == "INFO"


def test_validate_allowed_permission() -> None:
    """
    Deve aprovar quando a permissão estiver autorizada.
    """
    validator = PermissionValidator(
        allowed_permissions={"audio.control"}
    )

    plan = PlanWithPermission("audio.control")

    result = validator.validate(plan)

    assert result.success is True
    assert result.code == "PERMISSION_OK"
    assert result.severity == "INFO"


def test_validate_denied_permission() -> None:
    """
    Deve reprovar quando a permissão não estiver autorizada.
    """
    validator = PermissionValidator(
        allowed_permissions={"audio.control"}
    )

    plan = PlanWithPermission("admin")

    result = validator.validate(plan)

    assert result.success is False
    assert result.code == "PERMISSION_DENIED"
    assert result.severity == "ERROR"

    assert "admin" in result.message


def test_validate_missing_permission() -> None:
    """
    Deve reprovar quando o ActionPlan não possuir o atributo
    permission.
    """
    validator = PermissionValidator(
        allowed_permissions={"audio.control"}
    )

    result = validator.validate(ActionPlan())

    assert result.success is False
    assert result.code == "PERMISSION_DENIED"
    assert result.severity == "ERROR"


def test_repr_contains_number_of_permissions() -> None:
    """
    __repr__ deve informar a quantidade de permissões cadastradas.
    """
    validator = PermissionValidator(
        allowed_permissions={"A", "B", "C"}
    )

    representation = repr(validator)

    assert "PermissionValidator" in representation
    assert "allowed_permissions=3" in representation


