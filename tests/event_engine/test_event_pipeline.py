"""
Testes do
EventPipeline.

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

from event_engine.event_pipeline import (
    EventPipeline,
)


def create_event(
    severity: EventSeverity = (
        EventSeverity.INFO
    ),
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
            severity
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


def test_create_pipeline() -> None:
    """
    Deve criar o
    pipeline.
    """

    pipeline = (
        EventPipeline()
    )

    assert (
        pipeline.total_events
        == 0
    )

    assert (
        not pipeline.has_events
    )


def test_process_empty() -> None:
    """
    Deve retornar
    lista vazia.
    """

    pipeline = (
        EventPipeline()
    )

    result = (
        pipeline.process(
            []
        )
    )

    assert (
        result
        == []
    )

    assert (
        pipeline.total_events
        == 0
    )


def test_process_events() -> None:
    """
    Deve processar
    eventos.
    """

    pipeline = (
        EventPipeline()
    )

    result = (
        pipeline.process(
            [
                create_event(),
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
        pipeline.has_events
    )

    assert (
        pipeline.total_events
        == 1
    )


def test_prioritize_events() -> None:
    """
    Deve ordenar
    eventos.
    """

    pipeline = (
        EventPipeline()
    )

    result = (
        pipeline.process(
            [
                create_event(
                    EventSeverity.INFO,
                ),
                create_event(
                    EventSeverity.CRITICAL,
                    source="CH02",
                ),
                create_event(
                    EventSeverity.WARNING,
                    source="CH03",
                ),
            ]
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


def test_remove_duplicates() -> None:
    """
    Deve remover
    duplicados.
    """

    pipeline = (
        EventPipeline()
    )

    event = (
        create_event()
    )

    result = (
        pipeline.process(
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


def test_clear() -> None:
    """
    Deve limpar o
    pipeline.
    """

    pipeline = (
        EventPipeline()
    )

    pipeline.process(
        [
            create_event(),
        ]
    )

    pipeline.clear()

    assert (
        pipeline.total_events
        == 0
    )

    assert (
        not pipeline.has_events
    )


