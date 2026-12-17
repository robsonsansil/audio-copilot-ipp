"""
Testes unitários do LimitValidator.

Audio Copilot IPP
M2.7 — Validators

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.validators.limit_validator import LimitValidator


class FakeAction:
    """
    Action utilizada nos testes.
    """

    def __init__(self, parameters: dict[str, float | int]) -> None:
        self.parameters = parameters


def test_create_limit_validator() -> None:
    """
    Deve criar um LimitValidator.
    """
    validator = LimitValidator()

    assert isinstance(validator, LimitValidator)


def test_supports_returns_true() -> None:
    """
    Deve suportar qualquer Action.
    """
    validator = LimitValidator()

    assert validator.supports(FakeAction({})) is True


def test_validate_valid_parameter() -> None:
    """
    Deve aceitar um valor dentro do limite permitido.
    """
    validator = LimitValidator(
        limits={
            "gain": (-60.0, 20.0),
        }
    )

    action = FakeAction(
        parameters={
            "gain": 0.0,
        }
    )

    result = validator.validate(action)

    assert result.success is True
    assert result.validator == "LimitValidator"


def test_validate_lower_limit() -> None:
    """
    Deve aceitar exatamente o limite inferior.
    """
    validator = LimitValidator(
        limits={
            "gain": (-60.0, 20.0),
        }
    )

    action = FakeAction(
        parameters={
            "gain": -60.0,
        }
    )

    result = validator.validate(action)

    assert result.success is True


def test_validate_upper_limit() -> None:
    """
    Deve aceitar exatamente o limite superior.
    """
    validator = LimitValidator(
        limits={
            "gain": (-60.0, 20.0),
        }
    )

    action = FakeAction(
        parameters={
            "gain": 20.0,
        }
    )

    result = validator.validate(action)

    assert result.success is True


def test_validate_parameter_below_limit() -> None:
    """
    Deve rejeitar valor abaixo do limite.
    """
    validator = LimitValidator(
        limits={
            "gain": (-60.0, 20.0),
        }
    )

    action = FakeAction(
        parameters={
            "gain": -61.0,
        }
    )

    result = validator.validate(action)

    assert result.success is False
    assert result.validator == "LimitValidator"


def test_validate_parameter_above_limit() -> None:
    """
    Deve rejeitar valor acima do limite.
    """
    validator = LimitValidator(
        limits={
            "gain": (-60.0, 20.0),
        }
    )

    action = FakeAction(
        parameters={
            "gain": 21.0,
        }
    )

    result = validator.validate(action)

    assert result.success is False
    assert result.validator == "LimitValidator"


def test_ignore_parameter_without_limit() -> None:
    """
    Parâmetros sem limite definido devem ser ignorados.
    """
    validator = LimitValidator(
        limits={
            "gain": (-60.0, 20.0),
        }
    )

    action = FakeAction(
        parameters={
            "pan": 500,
        }
    )

    result = validator.validate(action)

    assert result.success is True


def test_preserve_action_reference() -> None:
    """
    Não deve modificar a referência da Action.
    """
    validator = LimitValidator(
        limits={
            "gain": (-60.0, 20.0),
        }
    )

    action = FakeAction(
        parameters={
            "gain": 10.0,
        }
    )

    action_id = id(action)

    validator.validate(action)

    assert id(action) == action_id


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """
    validator = LimitValidator(
        limits={
            "gain": (-60.0, 20.0),
        }
    )

    representation = repr(validator)

    assert "LimitValidator" in representation