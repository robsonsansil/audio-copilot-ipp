"""
test_exceptions.py

Testes unitários das exceções oficiais do Safety Engine.
"""

from __future__ import annotations

import pytest

from src.safety_engine.exceptions import (
    InvalidSafetyConfigurationError,
    InvalidSafetyResultError,
    InvalidSafetyRuleError,
    SafetyEngineError,
)


def test_all_exceptions_inherit_from_safety_engine_error() -> None:
    """
    Todas as exceções específicas devem herdar de SafetyEngineError.
    """
    assert issubclass(
        InvalidSafetyRuleError,
        SafetyEngineError,
    )

    assert issubclass(
        InvalidSafetyConfigurationError,
        SafetyEngineError,
    )

    assert issubclass(
        InvalidSafetyResultError,
        SafetyEngineError,
    )


def test_safety_engine_error_inherits_from_exception() -> None:
    """
    A exceção base deve herdar de Exception.
    """
    assert issubclass(
        SafetyEngineError,
        Exception,
    )


@pytest.mark.parametrize(
    "exception_class",
    [
        SafetyEngineError,
        InvalidSafetyRuleError,
        InvalidSafetyConfigurationError,
        InvalidSafetyResultError,
    ],
)
def test_exception_accepts_message(
    exception_class: type[Exception],
) -> None:
    """
    Todas as exceções devem aceitar mensagem.
    """
    message = "Test error."

    exception = exception_class(message)

    assert str(exception) == message


def test_raise_safety_engine_error() -> None:
    """
    Deve lançar SafetyEngineError.
    """
    with pytest.raises(SafetyEngineError):
        raise SafetyEngineError("Error.")


def test_raise_invalid_safety_rule_error() -> None:
    """
    Deve lançar InvalidSafetyRuleError.
    """
    with pytest.raises(InvalidSafetyRuleError):
        raise InvalidSafetyRuleError("Invalid rule.")


def test_raise_invalid_safety_configuration_error() -> None:
    """
    Deve lançar InvalidSafetyConfigurationError.
    """
    with pytest.raises(
        InvalidSafetyConfigurationError,
    ):
        raise InvalidSafetyConfigurationError(
            "Invalid configuration."
        )


def test_raise_invalid_safety_result_error() -> None:
    """
    Deve lançar InvalidSafetyResultError.
    """
    with pytest.raises(
        InvalidSafetyResultError,
    ):
        raise InvalidSafetyResultError(
            "Invalid result."
        )


