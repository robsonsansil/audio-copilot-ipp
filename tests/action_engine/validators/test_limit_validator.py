"""
Audio Copilot
Action Engine - LimitValidator

M2.7 — Validators

Testes unitários do LimitValidator.

Valida exclusivamente o comportamento esperado do Validator
responsável por verificar se os parâmetros permanecem dentro
dos limites permitidos.

Nenhum teste realiza integração com o Safety Engine,
Action Engine ou Drivers.
"""

from __future__ import annotations

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.limit_validator import LimitValidator
from src.action_engine.validators.validation_result import ValidationResult


class DummyPlan(ActionPlan):
    """
    ActionPlan utilizado para testes.

    Permite adicionar dinamicamente o atributo ``parameters``.
    """

    __slots__ = ("parameters",)


def test_supports_returns_true() -> None:
    """
    O Validator deve suportar qualquer ActionPlan.
    """
    validator = LimitValidator()

    assert validator.supports(ActionPlan()) is True


def test_validate_without_limits() -> None:
    """
    Sem limites configurados toda validação deve ser aprovada.
    """
    validator = LimitValidator()

    plan = DummyPlan()
    object.__setattr__(plan, "parameters", {})

    result = validator.validate(plan)

    assert isinstance(result, ValidationResult)
    assert result.success is True
    assert result.validator == "LimitValidator"
    assert result.message == "Limit validation succeeded."
    assert result.code == "LIMITS_OK"
    assert result.severity == "INFO"


def test_validate_valid_parameters() -> None:
    """
    Deve aprovar parâmetros dentro dos limites.
    """
    validator = LimitValidator(
        limits={
            "gain": (-60.0, 20.0),
            "pan": (-100.0, 100.0),
        }
    )

    plan = DummyPlan()
    object.__setattr__(
        plan,
        "parameters",
        {
            "gain": 10.0,
            "pan": 50.0,
        },
    )

    result = validator.validate(plan)

    assert result.success is True
    assert result.code == "LIMITS_OK"
    assert result.severity == "INFO"


def test_validate_parameter_out_of_range() -> None:
    """
    Deve rejeitar parâmetro fora dos limites.
    """
    validator = LimitValidator(
        limits={
            "gain": (-60.0, 20.0),
        }
    )

    plan = DummyPlan()
    object.__setattr__(
        plan,
        "parameters",
        {
            "gain": 35.0,
        },
    )

    result = validator.validate(plan)

    assert result.success is False
    assert result.validator == "LimitValidator"
    assert result.code == "LIMIT_EXCEEDED"
    assert result.severity == "ERROR"
    assert "out of allowed range" in result.message


def test_validate_parameters_not_dictionary() -> None:
    """
    Deve rejeitar quando parameters não for um dicionário.
    """
    validator = LimitValidator()

    plan = DummyPlan()
    object.__setattr__(plan, "parameters", "invalid")

    result = validator.validate(plan)

    assert result.success is False
    assert result.code == "INVALID_PARAMETERS"
    assert result.severity == "ERROR"


def test_validate_ignores_unconfigured_parameters() -> None:
    """
    Parâmetros sem limites configurados devem ser ignorados.
    """
    validator = LimitValidator(
        limits={
            "gain": (-60.0, 20.0),
        }
    )

    plan = DummyPlan()
    object.__setattr__(
        plan,
        "parameters",
        {
            "mute": True,
            "phantom": False,
        },
    )

    result = validator.validate(plan)

    assert result.success is True
    assert result.code == "LIMITS_OK"


def test_preserve_plan_reference() -> None:
    """
    O Validator não deve modificar o ActionPlan recebido.
    """
    validator = LimitValidator(
        limits={
            "gain": (-60.0, 20.0),
        }
    )

    parameters = {"gain": 0.0}

    plan = DummyPlan()
    object.__setattr__(plan, "parameters", parameters)

    validator.validate(plan)

    assert plan.parameters is parameters


def test_repr() -> None:
    """
    O __repr__ deve informar a quantidade de limites configurados.
    """
    validator = LimitValidator(
        limits={
            "gain": (-60.0, 20.0),
            "pan": (-100.0, 100.0),
            "freq": (20.0, 20000.0),
        }
    )

    representation = repr(validator)

    assert "LimitValidator" in representation
    assert "limits=3" in representation


