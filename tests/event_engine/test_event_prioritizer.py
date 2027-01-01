"""
Testes do
EventPrioritizer.

I-101
"""

from event_bus.event import (
    Event,
)
from event_bus.event_category import (
    EventCategory,
)
from event_bus.event_severity import (
    EventSeverity,
)
from event_bus.event_type import (
    EventType,
)

from event_engine.event_prioritizer import (
    EventPrioritizer,
)


def create_event(
    severity: EventSeverity,
) -> Event:
    """
    Cria um
    evento.
    """

    return Event(
        category=(
            EventCategory.CHANNEL
        ),
        type=(
            EventType.GAIN_CHANGED
        ),
        severity=(
            severity
        ),
        source=(
            "CH01"
        ),
        target=(
            "gain"
        ),
        old_value=(
            10
        ),
        new_value=(
            15
        ),
    )


def test_create_prioritizer() -> None:
    """
    Deve criar o
    priorizador.
    """

    prioritizer = (
        EventPrioritizer()
    )

    assert (
        prioritizer
        is not None
    )


def test_prioritize_empty() -> None:
    """
    Deve retornar
    lista vazia.
    """

    prioritizer = (
        EventPrioritizer()
    )

    result = (
        prioritizer.prioritize(
            []
        )
    )

    assert (
        result
        == []
    )


def test_prioritize_order() -> None:
    """
    Deve ordenar
    por severidade.
    """

    prioritizer = (
        EventPrioritizer()
    )

    events = [
        create_event(
            EventSeverity.INFO
        ),
        create_event(
            EventSeverity.CRITICAL
        ),
        create_event(
            EventSeverity.WARNING
        ),
    ]

    result = (
        prioritizer.prioritize(
            events
        )
    )

    assert (
        result[0].severity
        == EventSeverity.CRITICAL
    )

    assert (
        result[1].severity
        == EventSeverity.WARNING
    )

    assert (
        result[2].severity
        == EventSeverity.INFO
    )


def test_prioritize_single() -> None:
    """
    Deve manter
    único evento.
    """

    prioritizer = (
        EventPrioritizer()
    )

    event = (
        create_event(
            EventSeverity.INFO
        )
    )

    result = (
        prioritizer.prioritize(
            [
                event
            ]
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


