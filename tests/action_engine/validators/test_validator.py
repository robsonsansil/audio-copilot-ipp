"""
Audio Copilot
Action Engine - Validator

M2.7 — Validators

Testes da classe base Validator.
"""

from __future__ import annotations

import pytest

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.validation_result import ValidationResult
from src.action_engine.validators.validator import Validator


class DummyValidator(Validator):
    """
    Implementação simples utilizada apenas nos testes.
    """

    def supports(self, plan: ActionPlan) -> bool:
        return True

    def validate(self, plan: ActionPlan) -> ValidationResult:
        return ValidationResult(
            success=True,
            validator="DummyValidator",
            message="Validation succeeded.",
        )


def test_validator_supports_returns_true() -> None:
    """
    supports() deve retornar True quando implementado.
    """
    validator = DummyValidator()

    assert validator.supports(ActionPlan()) is True


def test_validator_validate_returns_validation_result() -> None:
    """
    validate() deve retornar um ValidationResult.
    """
    validator = DummyValidator()

    result = validator.validate(ActionPlan())

    assert isinstance(result, ValidationResult)
    assert result.success is True
    assert result.validator == "DummyValidator"
    assert result.message == "Validation succeeded."


def test_validator_repr() -> None:
    """
    __repr__ deve retornar o nome da classe.
    """
    validator = DummyValidator()

    assert repr(validator) == "DummyValidator()"


def test_validator_is_abstract() -> None:
    """
    Validator não pode ser instanciado diretamente.
    """
    with pytest.raises(TypeError):
        Validator()


