"""
test_exceptions.py

Testes unitários para as exceções do Learning Engine.
"""

from __future__ import annotations

import pytest

from src.learning_engine.exceptions import (
    InvalidLearningEngineError,
    InvalidLearningRecordError,
    LearningEngineError,
)


def test_all_exceptions_inherit_from_learning_engine_error() -> None:
    """
    Todas as exceções devem herdar de LearningEngineError.
    """
    exceptions = (
        InvalidLearningRecordError,
        InvalidLearningEngineError,
    )

    for exception in exceptions:
        assert issubclass(
            exception,
            LearningEngineError,
        )


def test_learning_engine_error_inherits_from_exception() -> None:
    """
    LearningEngineError deve herdar de Exception.
    """
    assert issubclass(
        LearningEngineError,
        Exception,
    )


@pytest.mark.parametrize(
    "exception",
    [
        LearningEngineError,
        InvalidLearningRecordError,
        InvalidLearningEngineError,
    ],
)
def test_exception_accepts_message(
    exception: type[Exception],
) -> None:
    """
    Todas as exceções devem aceitar uma mensagem.
    """
    message = "Erro de teste"

    error = exception(message)

    assert str(error) == message


def test_raise_invalid_learning_record_error() -> None:
    """
    Deve lançar InvalidLearningRecordError corretamente.
    """
    with pytest.raises(LearningEngineError):
        raise InvalidLearningRecordError(
            "Registro inválido."
        )


def test_raise_invalid_learning_engine_error() -> None:
    """
    Deve lançar InvalidLearningEngineError corretamente.
    """
    with pytest.raises(LearningEngineError):
        raise InvalidLearningEngineError(
            "Engine inválido."
        )


def test_raise_learning_engine_error() -> None:
    """
    Deve lançar LearningEngineError corretamente.
    """
    with pytest.raises(LearningEngineError):
        raise LearningEngineError(
            "Erro."
        )


