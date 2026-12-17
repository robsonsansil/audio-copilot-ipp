"""
Audio Copilot IPP
Tests - Action Queue

M2.3 — Queue

Testes unitários da fila oficial de execução do Action Engine.
"""

from __future__ import annotations

from threading import Thread

import pytest

from action_engine.models.action import Action
from action_engine.queue.action_queue import ActionQueue
from action_engine.queue.queue_exception import QueueEmptyError


def test_create_empty_queue():
    """Deve criar uma fila inicialmente vazia."""

    queue = ActionQueue()

    assert queue.is_empty()
    assert queue.size() == 0


def test_push_action():
    """Deve inserir uma Action na fila."""

    queue = ActionQueue()
    action = Action()

    queue.push(action)

    assert queue.size() == 1
    assert not queue.is_empty()


def test_push_multiple_actions():
    """Deve inserir múltiplas Actions."""

    queue = ActionQueue()

    queue.push(Action())
    queue.push(Action())
    queue.push(Action())

    assert queue.size() == 3


def test_pop_returns_same_action():
    """Deve retornar exatamente a mesma instância inserida."""

    queue = ActionQueue()
    action = Action()

    queue.push(action)

    assert queue.pop() is action
    assert queue.is_empty()


def test_peek_does_not_remove_action():
    """peek() não deve remover a Action."""

    queue = ActionQueue()
    action = Action()

    queue.push(action)

    assert queue.peek() is action
    assert queue.size() == 1


def test_priority_order():
    """Maior prioridade deve sair primeiro."""

    queue = ActionQueue()

    low = Action(priority=1)
    high = Action(priority=100)
    medium = Action(priority=50)

    queue.push(low)
    queue.push(high)
    queue.push(medium)

    assert queue.pop() is high
    assert queue.pop() is medium
    assert queue.pop() is low


def test_fifo_same_priority():
    """Prioridades iguais devem preservar FIFO."""

    queue = ActionQueue()

    a = Action(priority=10)
    b = Action(priority=10)
    c = Action(priority=10)

    queue.push(a)
    queue.push(b)
    queue.push(c)

    assert queue.pop() is a
    assert queue.pop() is b
    assert queue.pop() is c


def test_cancel_existing_action():
    """Deve cancelar uma Action existente."""

    queue = ActionQueue()

    action = Action()

    queue.push(action)

    assert queue.cancel(action.id) is True
    assert queue.is_empty()


def test_cancel_non_existing_action():
    """Cancelar Action inexistente deve retornar False."""

    queue = ActionQueue()

    assert queue.cancel("unknown-id") is False


def test_clear():
    """clear() deve remover todas as Actions."""

    queue = ActionQueue()

    queue.push(Action())
    queue.push(Action())
    queue.push(Action())

    queue.clear()

    assert queue.is_empty()
    assert queue.size() == 0


def test_pop_empty_queue():
    """pop() deve lançar QueueEmptyError."""

    queue = ActionQueue()

    with pytest.raises(QueueEmptyError):
        queue.pop()


def test_peek_empty_queue():
    """peek() deve lançar QueueEmptyError."""

    queue = ActionQueue()

    with pytest.raises(QueueEmptyError):
        queue.peek()


def test_preserve_action_id():
    """O ID da Action deve ser preservado."""

    queue = ActionQueue()

    action = Action(id="abc")

    queue.push(action)

    assert queue.pop().id == "abc"


def test_preserve_action_parameters():
    """Os parâmetros devem permanecer inalterados."""

    queue = ActionQueue()

    action = Action(
        parameters={
            "gain": 2.5,
            "frequency": 100,
        }
    )

    queue.push(action)

    result = queue.pop()

    assert result.parameters == {
        "gain": 2.5,
        "frequency": 100,
    }


def test_concurrent_push():
    """Múltiplas inserções simultâneas não devem corromper a fila."""

    queue = ActionQueue()

    def worker():
        for _ in range(100):
            queue.push(Action())

    threads = [Thread(target=worker) for _ in range(10)]

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    assert queue.size() == 1000


def test_concurrent_pop():
    """Múltiplas remoções simultâneas devem esvaziar corretamente a fila."""

    queue = ActionQueue()

    for _ in range(1000):
        queue.push(Action())

    def worker():
        while True:
            try:
                queue.pop()
            except QueueEmptyError:
                break

    threads = [Thread(target=worker) for _ in range(10)]

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    assert queue.is_empty()


def test_repr():
    """A representação textual deve conter informações úteis."""

    queue = ActionQueue()

    queue.push(Action())

    text = repr(queue)

    assert "ActionQueue" in text
    assert "size=1" in text