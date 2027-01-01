"""
Testes para exceptions.py
"""

from __future__ import annotations

import pytest

from src.decision_engine.exceptions import (
    DecisionEngineError,
    InvalidActionError,
    InvalidActionPlanError,
    InvalidConfidenceError,
    InvalidDecisionConfigurationError,
    InvalidDecisionError,
    InvalidDecisionResultError,
    InvalidPriorityError,
    ValidationError,
)


def test_all_exceptions_inherit_from_decision_engine_error() -> None:
    """
    Todas as exceções devem herdar de DecisionEngineError.
    """

    exceptions = (
        InvalidPriorityError,
        InvalidActionError,
        InvalidDecisionError,
        InvalidDecisionResultError,
        InvalidDecisionConfigurationError,
        InvalidConfidenceError,
        InvalidActionPlanError,
        ValidationError,
    )

    for exception in exceptions:
        assert issubclass(exception, DecisionEngineError)


def test_decision_engine_error_is_exception() -> None:
    """
    DecisionEngineError deve herdar de Exception.
    """

    assert issubclass(DecisionEngineError, Exception)


@pytest.mark.parametrize(
    "exception_type",
    [
        DecisionEngineError,
        InvalidPriorityError,
        InvalidActionError,
        InvalidDecisionError,
        InvalidDecisionResultError,
        InvalidDecisionConfigurationError,
        InvalidConfidenceError,
        InvalidActionPlanError,
        ValidationError,
    ],
)
def test_exception_message(exception_type: type[Exception]) -> None:
    """
    Todas as exceções devem preservar a mensagem.
    """

    message = "erro de teste"

    exception = exception_type(message)

    assert str(exception) == message


@pytest.mark.parametrize(
    "exception_type",
    [
        InvalidPriorityError,
        InvalidActionError,
        InvalidDecisionError,
        InvalidDecisionResultError,
        InvalidDecisionConfigurationError,
        InvalidConfidenceError,
        InvalidActionPlanError,
        ValidationError,
    ],
)
def test_exceptions_are_decision_engine_errors(
    exception_type: type[Exception],
) -> None:
    """
    Todas devem ser capturadas pela exceção base.
    """

    with pytest.raises(DecisionEngineError):
        raise exception_type("erro")


def test_decision_engine_error_can_be_raised() -> None:
    """
    A exceção base também pode ser utilizada diretamente.
    """

    with pytest.raises(DecisionEngineError):
        raise DecisionEngineError("erro")


def test_exception_repr_contains_message() -> None:
    """
    repr() deve conter a mensagem.
    """

    exception = InvalidDecisionError("falha")

    assert "falha" in repr(exception)


