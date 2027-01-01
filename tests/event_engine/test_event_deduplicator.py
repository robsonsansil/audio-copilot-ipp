"""
Testes do
EventDeduplicator.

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

from event_engine.event_deduplicator import (
    EventDeduplicator,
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


def test_create_deduplicator() -> None:
    """
    Deve criar o
    deduplicador.
    """

    deduplicator = (
        EventDeduplicator()
    )

    assert (
        deduplicator
        is not None
    )


def test_deduplicate_empty() -> None:
    """
    Deve retornar
    lista vazia.
    """

    deduplicator = (
        EventDeduplicator()
    )

    result = (
        deduplicator.deduplicate(
            []
        )
    )

    assert (
        result
        == []
    )


def test_remove_duplicates() -> None:
    """
    Deve remover
    duplicados.
    """

    deduplicator = (
        EventDeduplicator()
    )

    event = (
        create_event()
    )

    result = (
        deduplicator.deduplicate(
            [
                event,
                event,
            ]
        )
    )

    assert (
        len(
            result
        )
        == 1
    )


def test_keep_different_events() -> None:
    """
    Deve manter
    eventos
    diferentes.
    """

    deduplicator = (
        EventDeduplicator()
    )

    result = (
        deduplicator.deduplicate(
            [
                create_event(
                    source="CH01"
                ),
                create_event(
                    source="CH02"
                ),
            ]
        )
    )

    assert (
        len(
            result
        )
        == 2
    )


