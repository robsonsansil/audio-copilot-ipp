"""
Audio Copilot
Action Engine - M2.7 Validators

test_validator_exception.py

Testes unitários para ValidatorError.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.action_engine.validators.validator_exception import ValidatorError


def test_validator_error_inherits_exception() -> None:
    """
    Deve herdar de Exception.
    """
    error = ValidatorError("Validation failed.")

    assert isinstance(error, Exception)
    assert isinstance(error, ValidatorError)


def test_raise_validator_error() -> None:
    """
    Deve permitir lançamento da exceção.
    """
    with pytest.raises(ValidatorError):
        raise ValidatorError("Validation failed.")


def test_validator_error_message() -> None:
    """
    Deve preservar a mensagem informada.
    """
    message = "Validation failed."

    error = ValidatorError(message)

    assert str(error) == message


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """
    error = ValidatorError("Validation failed.")

    representation = repr(error)

    assert "ValidatorError" in representation
    assert "Validation failed." in representation


