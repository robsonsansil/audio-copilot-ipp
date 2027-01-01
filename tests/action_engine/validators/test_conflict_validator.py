"""
Audio Copilot
Action Engine - ConflictValidator

M2.7 — Validators

Testes unitários do ConflictValidator.

Valida exclusivamente o comportamento esperado do Validator
responsável por identificar conflitos previamente detectados
em um ActionPlan.

Nenhum teste realiza integração com o Safety Engine,
Action Engine ou Drivers.
"""

from __future__ import annotations

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.conflict_validator import (
    ConflictValidator,
)
from src.action_engine.validators.validation_result import ValidationResult


class FakePlan(ActionPlan):
    """
    ActionPlan utilizado para testes.

    Permite adicionar dinamicamente o atributo
    ``has_conflict``.
    """

    __slots__ = ("has_conflict",)


def test_supports_returns_true() -> None:
    """
    O Validator deve suportar qualquer ActionPlan.
    """
    validator = ConflictValidator()

    assert validator.supports(ActionPlan()) is True


def test_validate_without_conflict() -> None:
    """
    Quando não houver conflito a validação deve ser aprovada.
    """
    validator = ConflictValidator()

    result = validator.validate(ActionPlan())

    assert isinstance(result, ValidationResult)
    assert result.success is True
    assert result.validator == "ConflictValidator"
    assert result.message == "Conflict validation succeeded."
    assert result.code == "NO_CONFLICT"
    assert result.severity == "INFO"


def test_validate_with_conflict() -> None:
    """
    Deve reprovar quando houver conflito.
    """
    validator = ConflictValidator()

    plan = FakePlan()
    object.__setattr__(plan, "has_conflict", True)

    result = validator.validate(plan)

    assert result.success is False
    assert result.validator == "ConflictValidator"
    assert result.message == "Conflict detected."
    assert result.code == "CONFLICT_DETECTED"
    assert result.severity == "ERROR"


def test_validate_missing_has_conflict_attribute() -> None:
    """
    Quando o plano não possuir o atributo has_conflict
    deve assumir que não existe conflito.
    """
    validator = ConflictValidator()

    result = validator.validate(ActionPlan())

    assert result.success is True
    assert result.code == "NO_CONFLICT"
    assert result.severity == "INFO"


def test_preserve_plan_reference() -> None:
    """
    O Validator não deve modificar o ActionPlan recebido.
    """
    validator = ConflictValidator()

    plan = FakePlan()
    object.__setattr__(plan, "has_conflict", False)

    validator.validate(plan)

    assert plan.has_conflict is False


def test_repr() -> None:
    """
    O __repr__ deve retornar o nome da classe.
    """
    validator = ConflictValidator()

    assert repr(validator) == "ConflictValidator()"


