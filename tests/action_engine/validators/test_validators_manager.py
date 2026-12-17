"""
Audio Copilot IPP
Action Engine - M2.7 Validators

test_validator_manager.py

Testes unitários do ValidatorManager.

Autor: Audio Copilot IPP
"""

from __future__ import annotations

import pytest

from src.action_engine.validators.validation_result import ValidationResult
from src.action_engine.validators.validator import Validator
from src.action_engine.validators.validator_exception import ValidatorError
from src.action_engine.validators.validator_manager import ValidatorManager


class FakeAction:
    """Action utilizada nos testes."""


class ValidValidator(Validator):
    """Validator que sempre aprova."""

    def supports(self, action: object) -> bool:
        return True

    def validate(self, action: object) -> ValidationResult:
        return ValidationResult(
            success=True,
            message="Validation succeeded.",
            validator=self.__class__.__name__,
        )


class InvalidValidator(Validator):
    """Validator que sempre reprova."""

    def supports(self, action: object) -> bool:
        return True

    def validate(self, action: object) -> ValidationResult:
        return ValidationResult(
            success=False,
            message="Validation failed.",
            validator=self.__class__.__name__,
        )


class UnsupportedValidator(Validator):
    """Validator que não suporta a Action."""

    def supports(self, action: object) -> bool:
        return False

    def validate(self, action: object) -> ValidationResult:
        raise AssertionError("validate() não deveria ser chamado.")


def test_create_manager() -> None:
    """
    Deve criar um ValidatorManager vazio.
    """
    manager = ValidatorManager()

    assert isinstance(manager, ValidatorManager)


def test_validate_without_validators() -> None:
    """
    Deve considerar válida quando não existirem Validators.
    """
    manager = ValidatorManager()

    result = manager.validate(FakeAction())

    assert result.success is True
    assert result.validator == "ValidatorManager"


def test_validate_single_validator() -> None:
    """
    Deve executar um único Validator.
    """
    manager = ValidatorManager(
        validators=[
            ValidValidator(),
        ]
    )

    result = manager.validate(FakeAction())

    assert result.success is True
    assert result.validator == "ValidValidator"


def test_validate_multiple_validators() -> None:
    """
    Deve executar múltiplos Validators.
    """
    manager = ValidatorManager(
        validators=[
            ValidValidator(),
            ValidValidator(),
        ]
    )

    result = manager.validate(FakeAction())

    assert result.success is True
    # O manager deve devolver o último ValidationResult válido.
    assert result.validator == "ValidValidator"


def test_stop_on_first_failure() -> None:
    """
    Deve interromper na primeira falha.
    """
    manager = ValidatorManager(
        validators=[
            InvalidValidator(),
            ValidValidator(),
        ]
    )

    result = manager.validate(FakeAction())

    assert result.success is False
    assert result.validator == "InvalidValidator"


def test_ignore_unsupported_validator() -> None:
    """
    Validators que não suportam a Action devem ser ignorados.
    """
    manager = ValidatorManager(
        validators=[
            UnsupportedValidator(),
            ValidValidator(),
        ]
    )

    result = manager.validate(FakeAction())

    assert result.success is True
    assert result.validator == "ValidValidator"


def test_preserve_action_reference() -> None:
    """
    A referência da Action deve ser preservada.
    """
    action = FakeAction()

    manager = ValidatorManager(
        validators=[
            ValidValidator(),
        ]
    )

    manager.validate(action)

    assert action is action


def test_invalid_validator_registration() -> None:
    """
    Deve rejeitar objetos que não sejam Validators.
    """
    with pytest.raises(ValidatorError):
        ValidatorManager(
            validators=[
                object(),
            ]
        )


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """
    manager = ValidatorManager()

    representation = repr(manager)

    assert "ValidatorManager" in representation