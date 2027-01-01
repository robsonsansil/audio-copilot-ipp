"""
Audio Copilot
Action Engine - OperationModeValidator

M2.7 — Validators

Testes unitários do OperationModeValidator.

Valida exclusivamente o comportamento esperado do Validator
responsável por verificar a compatibilidade entre o modo
operacional de um ActionPlan e os modos permitidos.

Nenhum teste realiza integração com o Safety Engine,
Action Engine ou Drivers.
"""

from __future__ import annotations

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.operation_mode_validator import (
    OperationModeValidator,
)
from src.action_engine.validators.validation_result import ValidationResult


class FakePlan(ActionPlan):
    """
    ActionPlan utilizado para testes.

    Permite adicionar dinamicamente o atributo
    ``operation_mode``.
    """

    __slots__ = ("operation_mode",)


def test_supports_returns_true() -> None:
    """
    O Validator deve suportar qualquer ActionPlan.
    """
    validator = OperationModeValidator()

    assert validator.supports(ActionPlan()) is True


def test_validate_without_allowed_modes() -> None:
    """
    Sem modos configurados toda validação deve ser aprovada.
    """
    validator = OperationModeValidator()

    result = validator.validate(ActionPlan())

    assert isinstance(result, ValidationResult)
    assert result.success is True
    assert result.validator == "OperationModeValidator"
    assert result.message == "Operation mode validation succeeded."
    assert result.code == "OPERATION_MODE_OK"
    assert result.severity == "INFO"


def test_validate_allowed_mode() -> None:
    """
    Deve aceitar um modo operacional permitido.
    """
    validator = OperationModeValidator(
        allowed_modes={"LIVE", "REHEARSAL"},
    )

    plan = FakePlan()
    object.__setattr__(plan, "operation_mode", "LIVE")

    result = validator.validate(plan)

    assert result.success is True
    assert result.validator == "OperationModeValidator"
    assert result.message == "Operation mode validation succeeded."
    assert result.code == "OPERATION_MODE_OK"
    assert result.severity == "INFO"


def test_validate_denied_mode() -> None:
    """
    Deve rejeitar um modo operacional não permitido.
    """
    validator = OperationModeValidator(
        allowed_modes={"LIVE", "REHEARSAL"},
    )

    plan = FakePlan()
    object.__setattr__(plan, "operation_mode", "MAINTENANCE")

    result = validator.validate(plan)

    assert result.success is False
    assert result.validator == "OperationModeValidator"
    assert result.code == "INVALID_OPERATION_MODE"
    assert result.severity == "ERROR"
    assert "not allowed" in result.message.lower()


def test_validate_missing_operation_mode() -> None:
    """
    Quando o plano não possuir atributo operation_mode
    a validação deve considerar o valor None.
    """
    validator = OperationModeValidator(
        allowed_modes={"LIVE"},
    )

    result = validator.validate(ActionPlan())

    assert result.success is False
    assert result.code == "INVALID_OPERATION_MODE"
    assert result.severity == "ERROR"


def test_preserve_plan_reference() -> None:
    """
    O Validator não deve modificar o ActionPlan recebido.
    """
    validator = OperationModeValidator(
        allowed_modes={"LIVE"},
    )

    plan = FakePlan()
    object.__setattr__(plan, "operation_mode", "LIVE")

    validator.validate(plan)

    assert plan.operation_mode == "LIVE"


def test_repr() -> None:
    """
    O __repr__ deve informar a quantidade de modos permitidos.
    """
    validator = OperationModeValidator(
        allowed_modes={
            "LIVE",
            "REHEARSAL",
            "RECORDING",
        },
    )

    representation = repr(validator)

    assert "OperationModeValidator" in representation
    assert "allowed_modes=3" in representation


