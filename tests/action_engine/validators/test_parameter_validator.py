"""
Testes do ParameterValidator.

Audio Copilot IPP

M2.7 — Validators
"""

from __future__ import annotations

from src.action_engine.validators.parameter_validator import (
    ParameterValidator,
)
from src.action_engine.validators.validation_result import (
    ValidationResult,
)


class FakeAction:
    """
    Action utilizada nos testes.
    """

    def __init__(self, parameters: dict | None = None) -> None:
        self.parameters = parameters


def test_create_parameter_validator() -> None:
    """
    Deve criar um ParameterValidator.
    """
    validator = ParameterValidator()

    assert isinstance(validator, ParameterValidator)


def test_supports_method() -> None:
    """
    Deve suportar qualquer Action.
    """
    validator = ParameterValidator()

    assert validator.supports(FakeAction()) is True


def test_validate_without_required_parameters() -> None:
    """
    Sem parâmetros obrigatórios toda Action é válida.
    """
    validator = ParameterValidator()

    result = validator.validate(FakeAction(parameters={}))

    assert isinstance(result, ValidationResult)
    assert result.success is True
    assert result.message == "Validation succeeded."
    assert result.validator == "ParameterValidator"


def test_validate_valid_parameters() -> None:
    """
    Deve validar parâmetros corretos.
    """
    validator = ParameterValidator(
        required_parameters={
            "gain": float,
            "mute": bool,
        }
    )

    result = validator.validate(
        FakeAction(
            parameters={
                "gain": 12.5,
                "mute": False,
            }
        )
    )

    assert result.success is True
    assert result.message == "Validation succeeded."
    assert result.validator == "ParameterValidator"


def test_validate_missing_required_parameter() -> None:
    """
    Deve detectar parâmetro obrigatório ausente.
    """
    validator = ParameterValidator(
        required_parameters={
            "gain": float,
            "mute": bool,
        }
    )

    result = validator.validate(
        FakeAction(
            parameters={
                "gain": 10.0,
            }
        )
    )

    assert result.success is False
    assert result.message == "Missing required parameter 'mute'."
    assert result.validator == "ParameterValidator"


def test_validate_invalid_parameter_type() -> None:
    """
    Deve detectar tipo incorreto.
    """
    validator = ParameterValidator(
        required_parameters={
            "gain": float,
        }
    )

    result = validator.validate(
        FakeAction(
            parameters={
                "gain": "10",
            }
        )
    )

    assert result.success is False
    assert (
        result.message
        == "Parameter 'gain' must be of type float."
    )
    assert result.validator == "ParameterValidator"


def test_validate_parameters_not_dictionary() -> None:
    """
    Deve rejeitar parâmetros que não sejam um dicionário.
    """
    validator = ParameterValidator(
        required_parameters={
            "gain": float,
        }
    )

    action = FakeAction()
    action.parameters = ["gain", 10]

    result = validator.validate(action)

    assert result.success is False
    assert result.message == "Parameters must be a dictionary."
    assert result.validator == "ParameterValidator"


def test_preserve_action_reference() -> None:
    """
    Não deve modificar a Action recebida.
    """
    validator = ParameterValidator(
        required_parameters={
            "gain": float,
        }
    )

    action = FakeAction(
        parameters={
            "gain": 5.0,
        }
    )

    original = action

    validator.validate(action)

    assert action is original


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """
    validator = ParameterValidator(
        required_parameters={
            "gain": float,
            "mute": bool,
            "pan": float,
        }
    )

    representation = repr(validator)

    assert "ParameterValidator" in representation
    assert "required_parameters=3" in representation