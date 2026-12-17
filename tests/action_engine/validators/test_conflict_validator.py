"""
Testes do ConflictValidator.

Audio Copilot IPP

M2.7 — Validators
"""

from __future__ import annotations

from src.action_engine.validators.conflict_validator import ConflictValidator
from src.action_engine.validators.validation_result import ValidationResult


class FakeAction:
    """
    Action utilizada nos testes.
    """

    def __init__(self, has_conflict: bool = False) -> None:
        self.has_conflict = has_conflict


def test_create_conflict_validator() -> None:
    """
    Deve criar um ConflictValidator.
    """
    validator = ConflictValidator()

    assert isinstance(validator, ConflictValidator)


def test_supports_returns_true() -> None:
    """
    Deve suportar qualquer Action.
    """
    validator = ConflictValidator()

    assert validator.supports(FakeAction()) is True


def test_validate_without_conflict() -> None:
    """
    Deve aprovar uma Action sem conflito.
    """
    validator = ConflictValidator()

    result = validator.validate(
        FakeAction(has_conflict=False)
    )

    assert isinstance(result, ValidationResult)
    assert result.success is True
    assert result.validator == "ConflictValidator"


def test_validate_with_conflict() -> None:
    """
    Deve reprovar uma Action com conflito.
    """
    validator = ConflictValidator()

    result = validator.validate(
        FakeAction(has_conflict=True)
    )

    assert result.success is False
    assert result.validator == "ConflictValidator"
    assert result.message == "Conflict detected."


def test_validate_default_without_conflict() -> None:
    """
    Deve assumir ausência de conflito quando não informado.
    """
    validator = ConflictValidator()

    action = FakeAction()

    result = validator.validate(action)

    assert result.success is True
    assert result.validator == "ConflictValidator"


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """
    validator = ConflictValidator()

    representation = repr(validator)

    assert representation == "ConflictValidator()"