"""
Audio Copilot
Action Engine - Action Queue

M2.3 — Queue

Testes unitários do ActionQueue.
"""

from __future__ import annotations

import pytest

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.queue.action_queue import ActionQueue
from src.action_engine.queue.queue_exception import QueueEmptyError


def test_queue_starts_empty() -> None:
    """
    A fila deve iniciar vazia.
    """
    queue = ActionQueue()

    assert queue.is_empty()
    assert queue.size() == 0
    assert len(queue) == 0


def test_push_and_pop_plan() -> None:
    """
    Deve inserir e remover um ActionPlan.
    """
    queue = ActionQueue()

    plan = ActionPlan(priority=10)

    queue.push(plan)

    assert queue.size() == 1

    popped = queue.pop()

    assert popped == plan
    assert queue.is_empty()


def test_priority_order() -> None:
    """
    Planos com maior prioridade devem ser executados primeiro.
    """
    queue = ActionQueue()

    low = ActionPlan(priority=1)
    medium = ActionPlan(priority=5)
    high = ActionPlan(priority=10)

    queue.push(low)
    queue.push(high)
    queue.push(medium)

    assert queue.pop() == high
    assert queue.pop() == medium
    assert queue.pop() == low


def test_fifo_for_same_priority() -> None:
    """
    Prioridades iguais devem respeitar ordem de chegada.
    """
    queue = ActionQueue()

    first = ActionPlan(priority=5)
    second = ActionPlan(priority=5)
    third = ActionPlan(priority=5)

    queue.push(first)
    queue.push(second)
    queue.push(third)

    assert queue.pop() == first
    assert queue.pop() == second
    assert queue.pop() == third


def test_peek_does_not_remove_plan() -> None:
    """
    Peek não deve remover o plano da fila.
    """
    queue = ActionQueue()

    plan = ActionPlan(priority=3)

    queue.push(plan)

    assert queue.peek() == plan
    assert queue.size() == 1


def test_cancel_existing_plan() -> None:
    """
    Deve remover um plano existente.
    """
    queue = ActionQueue()

    plan = ActionPlan(priority=1)

    queue.push(plan)

    assert queue.cancel(plan.id) is True
    assert queue.is_empty()


def test_cancel_unknown_plan_returns_false() -> None:
    """
    Cancelar plano inexistente deve retornar False.
    """
    queue = ActionQueue()

    assert queue.cancel("unknown-plan") is False


def test_clear_queue() -> None:
    """
    Deve remover todos os planos.
    """
    queue = ActionQueue()

    queue.push(ActionPlan(priority=1))
    queue.push(ActionPlan(priority=2))
    queue.push(ActionPlan(priority=3))

    assert queue.size() == 3

    queue.clear()

    assert queue.is_empty()


def test_len_returns_queue_size() -> None:
    """
    __len__ deve refletir o tamanho da fila.
    """
    queue = ActionQueue()

    queue.push(ActionPlan())
    queue.push(ActionPlan())

    assert len(queue) == 2


def test_repr_contains_queue_size() -> None:
    """
    repr deve conter o tamanho da fila.
    """
    queue = ActionQueue()

    queue.push(ActionPlan())

    representation = repr(queue)

    assert "ActionQueue" in representation
    assert "size=1" in representation


def test_pop_empty_queue_raises_exception() -> None:
    """
    Pop em fila vazia deve lançar QueueEmptyError.
    """
    queue = ActionQueue()

    with pytest.raises(QueueEmptyError):
        queue.pop()


def test_peek_empty_queue_raises_exception() -> None:
    """
    Peek em fila vazia deve lançar QueueEmptyError.
    """
    queue = ActionQueue()

    with pytest.raises(QueueEmptyError):
        queue.peek()


