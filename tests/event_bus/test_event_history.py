"""
Testes do
EventHistory.
"""

from event_bus.event import (
    Event,
)
from event_bus.event_category import (
    EventCategory,
)
from event_bus.event_filter import (
    EventFilter,
)
from event_bus.event_history import (
    EventHistory,
)
from event_bus.event_severity import (
    EventSeverity,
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
            EventCategory.CHANNEL
        ),
        type=(
            EventType.GAIN_CHANGED
        ),
        severity=(
            EventSeverity.INFO
        ),
        source=(
            f"CH{index:02}"
        ),
        destination="Mixer",
        target="Gain",
        old_value=index,
        new_value=index + 1,
    )


def test_create_history() -> None:
    """
    Deve criar um
    histórico vazio.
    """

    history = (
        EventHistory()
    )

    assert (
        history.is_empty
        is True
    )

    assert (
        history.total_events
        == 0
    )


def test_add_event() -> None:
    """
    Deve adicionar
    evento.
    """

    history = (
        EventHistory()
    )

    event = (
        create_event()
    )

    history.add(
        event
    )

    assert (
        history.total_events
        == 1
    )

    assert (
        history.last_event
        is event
    )


def test_extend_events() -> None:
    """
    Deve adicionar
    vários eventos.
    """

    history = (
        EventHistory()
    )

    history.extend(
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
        history.total_events
        == 3
    )


def test_first_event() -> None:
    """
    Deve retornar
    primeiro evento.
    """

    history = (
        EventHistory()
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

    history.add(
        event1
    )

    history.add(
        event2
    )

    assert (
        history.first_event
        is event1
    )


def test_last_event() -> None:
    """
    Deve retornar
    último evento.
    """

    history = (
        EventHistory()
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

    history.add(
        event1
    )

    history.add(
        event2
    )

    assert (
        history.last_event
        is event2
    )


def test_first_event_empty() -> None:
    """
    Histórico vazio
    não possui
    primeiro evento.
    """

    history = (
        EventHistory()
    )

    assert (
        history.first_event
        is None
    )


def test_last_event_empty() -> None:
    """
    Histórico vazio
    não possui
    último evento.
    """

    history = (
        EventHistory()
    )

    assert (
        history.last_event
        is None
    )


def test_clear() -> None:
    """
    Deve limpar
    histórico.
    """

    history = (
        EventHistory()
    )

    history.add(
        create_event()
    )

    history.clear()

    assert (
        history.is_empty
        is True
    )


def test_find() -> None:
    """
    Deve localizar
    evento.
    """

    history = (
        EventHistory()
    )

    event = (
        create_event()
    )

    history.add(
        event
    )

    event_filter = (
        EventFilter()
    )

    event_filter.add_category(
        EventCategory.CHANNEL
    )

    result = (
        history.find(
            event_filter
        )
    )

    assert (
        len(
            result
        )
        == 1
    )

    assert (
        result[0]
        is event
    )


def test_find_none() -> None:
    """
    Não deve
    localizar
    eventos.
    """

    history = (
        EventHistory()
    )

    history.add(
        create_event()
    )

    event_filter = (
        EventFilter()
    )

    event_filter.add_category(
        EventCategory.SYSTEM
    )

    result = (
        history.find(
            event_filter
        )
    )

    assert (
        len(
            result
        )
        == 0
    )


def test_to_list() -> None:
    """
    Deve converter
    para lista.
    """

    history = (
        EventHistory()
    )

    history.add(
        create_event(
            1
        )
    )

    history.add(
        create_event(
            2
        )
    )

    events = (
        history.to_list()
    )

    assert (
        len(
            events
        )
        == 2
    )


def test_len() -> None:
    """
    Deve retornar
    quantidade.
    """

    history = (
        EventHistory()
    )

    history.add(
        create_event()
    )

    assert (
        len(
            history
        )
        == 1
    )


def test_iter() -> None:
    """
    Deve permitir
    iteração.
    """

    history = (
        EventHistory()
    )

    history.extend(
        [
            create_event(
                1
            ),
            create_event(
                2
            ),
        ]
    )

    total = (
        0
    )

    for _ in history:

        total += (
            1
        )

    assert (
        total
        == 2
    )


def test_total_after_clear() -> None:
    """
    Deve atualizar
    total após
    limpeza.
    """

    history = (
        EventHistory()
    )

    history.add(
        create_event()
    )

    history.clear()

    assert (
        history.total_events
        == 0
    )


def test_history_order() -> None:
    """
    Deve manter
    ordem dos
    eventos.
    """

    history = (
        EventHistory()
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

    history.add(
        event1
    )

    history.add(
        event2
    )

    events = (
        history.to_list()
    )

    assert (
        events[0]
        is event1
    )

    assert (
        events[1]
        is event2
    )


