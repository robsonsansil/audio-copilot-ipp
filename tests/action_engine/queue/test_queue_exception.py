"""
Audio Copilot
Tests - Queue Exceptions

M2.3 — Queue

Testes unitários das exceções oficiais do Action Queue.
"""

from __future__ import annotations

import pytest

from action_engine.queue.queue_exception import (
    QueueEmptyError,
    QueueError,
)


def test_queue_error_inherits_exception():
    """QueueError deve herdar de Exception."""

    assert issubclass(QueueError, Exception)


def test_queue_empty_error_inherits_queue_error():
    """QueueEmptyError deve herdar de QueueError."""

    assert issubclass(QueueEmptyError, QueueError)


def test_raise_queue_error():
    """Deve ser possível lançar QueueError."""

    with pytest.raises(QueueError):
        raise QueueError("Erro da fila.")


def test_raise_queue_empty_error():
    """Deve ser possível lançar QueueEmptyError."""

    with pytest.raises(QueueEmptyError):
        raise QueueEmptyError("Fila vazia.")


def test_queue_error_message():
    """A mensagem da exceção deve ser preservada."""

    message = "Erro da fila."

    with pytest.raises(QueueError) as exc:
        raise QueueError(message)

    assert str(exc.value) == message


def test_queue_empty_error_message():
    """A mensagem da exceção deve ser preservada."""

    message = "Fila vazia."

    with pytest.raises(QueueEmptyError) as exc:
        raise QueueEmptyError(message)

    assert str(exc.value) == message


def test_repr():
    """A representação textual deve conter o nome da exceção."""

    exception = QueueEmptyError("Fila vazia.")

    assert "QueueEmptyError" in repr(exception)
    assert "Fila vazia." in repr(exception)


