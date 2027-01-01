"""
Testes do
EventQueue.
"""

from event_bus.event import (
    Event,
)
from event_bus.event_category import (
    EventCategory,
)
from event_bus.event_queue import (
    EventQueue,
)
from event_bus.event_type import (
    EventType,
)


def create_event(
    index: int = 1,
) -> Event:
    """
    Cria um evento
    para testes.
    """

    return Event(
        category=(
            EventCategory.SYSTEM
        ),
        type=(
            EventType.EVENT_PUBLISHED
        ),
        source=(
            f"Source{index}"
        ),
        destination=(
            f"Dest{index}"
        ),
    )


def test_create_queue() -> None:
    """
    Deve criar
    fila vazia.
    """

    queue = (
        EventQueue()
    )

    assert (
        queue.is_empty
        is True
    )

    assert (
        queue.size
        == 0
    )


def test_push() -> None:
    """
    Deve adicionar
    evento.
    """

    queue = (
        EventQueue()
    )

    queue.push(
        create_event()
    )

    assert (
        queue.size
        == 1
    )


def test_pop() -> None:
    """
    Deve remover
    evento.
    """

    queue = (
        EventQueue()
    )

    event = (
        create_event()
    )

    queue.push(
        event
    )

    popped = (
        queue.pop()
    )

    assert (
        popped
        is event
    )

    assert (
        queue.is_empty
        is True
    )


def test_pop_empty() -> None:
    """
    Remover de fila
    vazia retorna
    None.
    """

    queue = (
        EventQueue()
    )

    assert (
        queue.pop()
        is None
    )


def test_peek() -> None:
    """
    Deve retornar
    primeiro evento.
    """

    queue = (
        EventQueue()
    )

    event = (
        create_event()
    )

    queue.push(
        event
    )

    assert (
        queue.peek()
        is event
    )

    assert (
        queue.size
        == 1
    )


def test_peek_empty() -> None:
    """
    Peek em fila
    vazia.
    """

    queue = (
        EventQueue()
    )

    assert (
        queue.peek()
        is None
    )


def test_clear() -> None:
    """
    Deve limpar
    fila.
    """

    queue = (
        EventQueue()
    )

    queue.push(
        create_event(
            1
        )
    )

    queue.push(
        create_event(
            2
        )
    )

    queue.clear()

    assert (
        queue.is_empty
        is True
    )


def test_extend() -> None:
    """
    Deve adicionar
    vários eventos.
    """

    queue = (
        EventQueue()
    )

    queue.extend(
        [
            create_event(
                1
            ),
            create_event(
                2
            ),
            create_event(
                3
            ),
        ]
    )

    assert (
        queue.size
        == 3
    )


def test_fifo_order() -> None:
    """
    Deve manter
    ordem FIFO.
    """

    queue = (
        EventQueue()
    )

    event1 = (
        create_event(
            1
        )
    )

    event2 = (
        create_event(
            2
        )
    )

    queue.push(
        event1
    )

    queue.push(
        event2
    )

    assert (
        queue.pop()
        is event1
    )

    assert (
        queue.pop()
        is event2
    )


def test_to_list() -> None:
    """
    Deve converter
    para lista.
    """

    queue = (
        EventQueue()
    )

    event1 = (
        create_event(
            1
        )
    )

    event2 = (
        create_event(
            2
        )
    )

    queue.push(
        event1
    )

    queue.push(
        event2
    )

    events = (
        queue.to_list()
    )

    assert (
        len(
            events
        )
        == 2
    )

    assert (
        events[0]
        is event1
    )

    assert (
        events[1]
        is event2
    )


def test_len() -> None:
    """
    Deve retornar
    tamanho.
    """

    queue = (
        EventQueue()
    )

    queue.push(
        create_event()
    )

    assert (
        len(
            queue
        )
        == 1
    )


def test_iter() -> None:
    """
    Deve permitir
    iteração.
    """

    queue = (
        EventQueue()
    )

    queue.push(
        create_event(
            1
        )
    )

    queue.push(
        create_event(
            2
        )
    )

    count = (
        0
    )

    for _ in queue:

        count += (
            1
        )

    assert (
        count
        == 2
    )


def test_size_after_pop() -> None:
    """
    Deve atualizar
    tamanho após
    remoção.
    """

    queue = (
        EventQueue()
    )

    queue.push(
        create_event()
    )

    queue.pop()

    assert (
        queue.size
        == 0
    )


def test_size_after_clear() -> None:
    """
    Deve atualizar
    tamanho após
    limpeza.
    """

    queue = (
        EventQueue()
    )

    queue.push(
        create_event(
            1
        )
    )

    queue.push(
        create_event(
            2
        )
    )

    queue.clear()

    assert (
        queue.size
        == 0
    )


