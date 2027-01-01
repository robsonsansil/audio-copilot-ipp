"""
Testes do
EventAggregator.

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

from event_engine.event_aggregator import (
    EventAggregator,
)


def create_event(
    *,
    source: str = "CH01",
    target: str = "gain",
    old_value: object = 10,
    new_value: object = 15,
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
            EventSeverity.INFO
        ),
        source=(
            source
        ),
        target=(
            target
        ),
        old_value=(
            old_value
        ),
        new_value=(
            new_value
        ),
    )


def test_create_aggregator() -> None:
    """
    Deve criar o
    agregador.
    """

    aggregator = (
        EventAggregator()
    )

    assert (
        aggregator
        is not None
    )


def test_aggregate_empty() -> None:
    """
    Deve retornar
    lista vazia.
    """

    aggregator = (
        EventAggregator()
    )

    result = (
        aggregator.aggregate(
            []
        )
    )

    assert (
        result
        == []
    )


def test_keep_single_event() -> None:
    """
    Deve manter um
    único evento.
    """

    aggregator = (
        EventAggregator()
    )

    event = (
        create_event()
    )

    result = (
        aggregator.aggregate(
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


def test_keep_multiple_events() -> None:
    """
    Deve manter
    todos os
    eventos.
    """

    aggregator = (
        EventAggregator()
    )

    result = (
        aggregator.aggregate(
            [
                create_event(
                    source="CH01"
                ),
                create_event(
                    source="CH02"
                ),
                create_event(
                    source="CH03"
                ),
            ]
        )
    )

    assert (
        len(
            result
        )
        == 3
    )


