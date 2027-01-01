"""
Audio Copilot
Action Engine - ParameterValidator

M2.7 — Validators

Testes unitários do ParameterValidator.

Valida exclusivamente o comportamento esperado do Validator
responsável por verificar os parâmetros obrigatórios de um
ActionPlan.

Nenhum teste realiza integração com o Safety Engine,
Action Engine ou Drivers.
"""

from __future__ import annotations

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.parameter_validator import (
    ParameterValidator,
)
from src.action_engine.validators.validation_result import ValidationResult


class DummyPlan(ActionPlan):
    """
    ActionPlan utilizado para testes.

    Permite adicionar dinamicamente o atributo ``parameters``.
    """

    __slots__ = ("parameters",)


def test_create_parameter_validator() -> None:
    """
    Deve criar corretamente um ParameterValidator.
    """
    validator = ParameterValidator()

    assert isinstance(validator, ParameterValidator)


def test_supports_method() -> None:
    """
    O Validator deve suportar qualquer ActionPlan.
    """
    validator = ParameterValidator()

    assert validator.supports(ActionPlan()) is True


def test_validate_without_required_parameters() -> None:
    """
    Sem parâmetros obrigatórios toda validação deve ser aprovada.
    """
    validator = ParameterValidator()

    result = validator.validate(ActionPlan())

    assert isinstance(result, ValidationResult)
    assert result.success is True
    assert result.validator == "ParameterValidator"
    assert result.message == "Parameter validation succeeded."
    assert result.code == "PARAMETERS_OK"
    assert result.severity == "INFO"


def test_validate_valid_parameters() -> None:
    """
    Deve aceitar parâmetros válidos.
    """
    validator = ParameterValidator(
        required_parameters={
            "gain": float,
            "mute": bool,
        }
    )

    plan = DummyPlan()
    object.__setattr__(
        plan,
        "parameters",
        {
            "gain": 12.5,
            "mute": False,
        },
    )

    result = validator.validate(plan)

    assert result.success is True
    assert result.message == "Parameter validation succeeded."
    assert result.code == "PARAMETERS_OK"
    assert result.severity == "INFO"


def test_validate_missing_required_parameter() -> None:
    """
    Deve rejeitar parâmetros obrigatórios ausentes.
    """
    validator = ParameterValidator(
        required_parameters={
            "gain": float,
            "mute": bool,
        }
    )

    plan = DummyPlan()
    object.__setattr__(
        plan,
        "parameters",
        {
            "gain": 5.0,
        },
    )

    result = validator.validate(plan)

    assert result.success is False
    assert result.code == "MISSING_PARAMETER"
    assert result.severity == "ERROR"
    assert "mute" in result.message


def test_validate_invalid_parameter_type() -> None:
    """
    Deve rejeitar parâmetros com tipo incorreto.
    """
    validator = ParameterValidator(
        required_parameters={
            "gain": float,
        }
    )

    plan = DummyPlan()
    object.__setattr__(
        plan,
        "parameters",
        {
            "gain": "12",
        },
    )

    result = validator.validate(plan)

    assert result.success is False
    assert result.code == "INVALID_PARAMETER_TYPE"
    assert result.severity == "ERROR"
    assert "gain" in result.message


def test_validate_parameters_not_dictionary() -> None:
    """
    Deve rejeitar quando parameters não for um dicionário.
    """
    validator = ParameterValidator(
        required_parameters={
            "gain": float,
        }
    )

    plan = DummyPlan()
    object.__setattr__(plan, "parameters", "invalid")

    result = validator.validate(plan)

    assert result.success is False
    assert result.code == "INVALID_PARAMETERS"
    assert result.severity == "ERROR"


def test_preserve_plan_reference() -> None:
    """
    O Validator nunca deve alterar os parâmetros recebidos.
    """
    validator = ParameterValidator(
        required_parameters={
            "gain": float,
        }
    )

    parameters = {"gain": 5.5}

    plan = DummyPlan()
    object.__setattr__(plan, "parameters", parameters)

    validator.validate(plan)

    assert plan.parameters is parameters


def test_repr() -> None:
    """
    O __repr__ deve informar a quantidade de parâmetros obrigatórios.
    """
    validator = ParameterValidator(
        required_parameters={
            "gain": float,
            "mute": bool,
            "pan": int,
        }
    )

    representation = repr(validator)

    assert "ParameterValidator" in representation
    assert "required_parameters=3" in representation


