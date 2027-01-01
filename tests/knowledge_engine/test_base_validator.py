"""
Testes da classe BaseValidator.
"""

from __future__ import annotations

from pathlib import Path

from knowledge_engine.validators.base_validator import BaseValidator
from knowledge_engine.validators.validation_error import ValidationError
from knowledge_engine.validators.validation_result import ValidationResult


class DummyValidator(BaseValidator):
    """
    Implementação simples utilizada apenas para testes.
    """

    def validate(
        self,
        source: Path | dict | list,
    ) -> ValidationResult:
        self.reset()

        if source is None:
            self.result.add(
                ValidationError(
                    validator=self.name,
                    file="",
                    field="source",
                    message="Fonte inválida.",
                )
            )

        return self.result


def test_validator_name() -> None:
    """
    Deve retornar o nome da classe.
    """
    validator = DummyValidator()

    assert validator.name == "DummyValidator"


def test_string_representation() -> None:
    """
    Deve retornar o nome da classe ao converter para string.
    """
    validator = DummyValidator()

    assert str(validator) == "DummyValidator"


def test_result_initially_valid() -> None:
    """
    Um novo validador deve iniciar sem erros.
    """
    validator = DummyValidator()

    assert validator.result.is_valid is True
    assert validator.result.error_count == 0


def test_validate_returns_validation_result() -> None:
    """
    O método validate deve retornar um ValidationResult.
    """
    validator = DummyValidator()

    result = validator.validate({})

    assert isinstance(result, ValidationResult)
    assert result.is_valid


def test_validate_adds_error() -> None:
    """
    Deve adicionar erro quando a fonte for inválida.
    """
    validator = DummyValidator()

    result = validator.validate(None)

    assert result.is_valid is False
    assert result.error_count == 1

    error = result.errors[0]

    assert error.validator == "DummyValidator"
    assert error.field == "source"


def test_reset_clears_previous_errors() -> None:
    """
    O método reset deve limpar erros anteriores.
    """
    validator = DummyValidator()

    validator.validate(None)

    assert validator.result.error_count == 1

    validator.reset()

    assert validator.result.is_valid is True
    assert validator.result.error_count == 0


def test_multiple_validations_are_independent() -> None:
    """
    Cada validação deve começar com um ValidationResult limpo.
    """
    validator = DummyValidator()

    validator.validate(None)

    assert validator.result.error_count == 1

    validator.validate({})

    assert validator.result.is_valid is True
    assert validator.result.error_count == 0


