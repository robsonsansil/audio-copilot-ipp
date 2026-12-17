"""
Testes do OperationModeValidator.

Audio Copilot IPP

M2.7 — Validators
"""

from __future__ import annotations

from src.action_engine.validators.operation_mode_validator import (
    OperationModeValidator,
)
from src.action_engine.validators.validation_result import ValidationResult


class FakeAction:
    """
    Action utilizada nos testes.
    """

    def __init__(self, operation_mode: str | None = None) -> None:
        self.operation_mode = operation_mode


def test_create_operation_mode_validator() -> None:
    """
    Deve criar um OperationModeValidator.
    """
    validator = OperationModeValidator()

    assert isinstance(validator, OperationModeValidator)


def test_supports_method() -> None:
    """
    Deve suportar qualquer Action.
    """
    validator = OperationModeValidator()

    assert validator.supports(FakeAction()) is True


def test_validate_without_allowed_modes() -> None:
    """
    Sem modos configurados toda Action é válida.
    """
    validator = OperationModeValidator()

    result = validator.validate(FakeAction(operation_mode="service"))

    assert isinstance(result, ValidationResult)
    assert result.success is True
    assert result.message == "Validation succeeded."
    assert result.validator == "OperationModeValidator"


def test_validate_allowed_mode() -> None:
    """
    Deve aceitar modo operacional permitido.
    """
    validator = OperationModeValidator(
        allowed_modes={
            "service",
            "rehearsal",
            "maintenance",
        }
    )

    result = validator.validate(
        FakeAction(operation_mode="service")
    )

    assert result.success is True
    assert result.message == "Validation succeeded."
    assert result.validator == "OperationModeValidator"


def test_validate_disallowed_mode() -> None:
    """
    Deve rejeitar modo operacional incompatível.
    """
    validator = OperationModeValidator(
        allowed_modes={
            "service",
            "rehearsal",
        }
    )

    result = validator.validate(
        FakeAction(operation_mode="maintenance")
    )

    assert result.success is False
    assert (
        result.message
        == "Operation mode 'maintenance' is not allowed."
    )
    assert result.validator == "OperationModeValidator"


def test_preserve_action_reference() -> None:
    """
    Não deve modificar a Action recebida.
    """
    validator = OperationModeValidator(
        allowed_modes={"service"}
    )

    action = FakeAction(operation_mode="service")
    original = action

    validator.validate(action)

    assert action is original


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """
    validator = OperationModeValidator(
        allowed_modes={
            "service",
            "rehearsal",
            "maintenance",
        }
    )

    representation = repr(validator)

    assert "OperationModeValidator" in representation
    assert "allowed_modes=3" in representation