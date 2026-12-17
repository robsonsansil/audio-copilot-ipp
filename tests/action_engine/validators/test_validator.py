"""
Audio Copilot IPP
Action Engine - M2.7 Validators

test_validator.py

Testes unitários da classe base Validator.

Autor: Audio Copilot IPP
"""

from __future__ import annotations

import pytest

from src.action_engine.validators.validation_result import ValidationResult
from src.action_engine.validators.validator import Validator


class FakeValidator(Validator):
    """
    Implementação simples da classe base Validator
    utilizada durante os testes.
    """

    def supports(self, action: object) -> bool:
        return True

    def validate(self, action: object) -> ValidationResult:
        return ValidationResult(
            success=True,
            message="Validation succeeded.",
            validator=self.__class__.__name__,
        )


def test_create_validator() -> None:
    """
    Deve criar um Validator concreto.
    """
    validator = FakeValidator()

    assert isinstance(validator, Validator)


def test_supports_method() -> None:
    """
    Deve implementar o método supports().
    """
    validator = FakeValidator()

    assert validator.supports(object()) is True


def test_validate_method() -> None:
    """
    Deve implementar o método validate().
    """
    validator = FakeValidator()

    result = validator.validate(object())

    assert result.success is True
    assert result.validator == "FakeValidator"


def test_validate_returns_validation_result() -> None:
    """
    O método validate() deve retornar ValidationResult.
    """
    validator = FakeValidator()

    result = validator.validate(object())

    assert isinstance(result, ValidationResult)


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """
    validator = FakeValidator()

    representation = repr(validator)

    assert "FakeValidator" in representation


def test_validator_is_abstract() -> None:
    """
    A classe Validator não pode ser instanciada diretamente.
    """
    with pytest.raises(TypeError):
        Validator()