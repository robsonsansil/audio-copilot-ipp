"""
Testes do
EventFilter.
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
from event_bus.event_severity import (
    EventSeverity,
)
from event_bus.event_type import (
    EventType,
)


def create_event() -> Event:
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
            EventSeverity.WARNING
        ),
        source="CH01",
        destination="Mixer",
        target="Gain",
        old_value=5,
        new_value=10,
    )


def test_create_filter() -> None:
    """
    Deve criar
    filtro vazio.
    """

    event_filter = (
        EventFilter()
    )

    assert (
        event_filter.is_empty
        is True
    )


def test_add_category() -> None:
    """
    Deve adicionar
    categoria.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_category(
        EventCategory.CHANNEL
    )

    assert (
        EventCategory.CHANNEL
        in event_filter.categories
    )


def test_add_type() -> None:
    """
    Deve adicionar
    tipo.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_type(
        EventType.GAIN_CHANGED
    )

    assert (
        EventType.GAIN_CHANGED
        in event_filter.types
    )


def test_add_severity() -> None:
    """
    Deve adicionar
    severidade.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_severity(
        EventSeverity.WARNING
    )

    assert (
        EventSeverity.WARNING
        in event_filter.severities
    )


def test_add_source() -> None:
    """
    Deve adicionar
    origem.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_source(
        "CH01"
    )

    assert (
        "CH01"
        in event_filter.sources
    )


def test_add_destination() -> None:
    """
    Deve adicionar
    destino.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_destination(
        "Mixer"
    )

    assert (
        "Mixer"
        in event_filter.destinations
    )


def test_add_target() -> None:
    """
    Deve adicionar
    alvo.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_target(
        "Gain"
    )

    assert (
        "Gain"
        in event_filter.targets
    )


def test_clear() -> None:
    """
    Deve limpar
    filtros.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_category(
        EventCategory.CHANNEL
    )

    event_filter.add_type(
        EventType.GAIN_CHANGED
    )

    event_filter.add_source(
        "CH01"
    )

    event_filter.clear()

    assert (
        event_filter.is_empty
        is True
    )


def test_match_empty_filter() -> None:
    """
    Filtro vazio
    aceita todos.
    """

    event_filter = (
        EventFilter()
    )

    assert (
        event_filter.matches(
            create_event()
        )
        is True
    )


def test_match_category() -> None:
    """
    Deve casar
    categoria.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_category(
        EventCategory.CHANNEL
    )

    assert (
        event_filter.matches(
            create_event()
        )
        is True
    )


def test_not_match_category() -> None:
    """
    Não deve casar
    categoria.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_category(
        EventCategory.SYSTEM
    )

    assert (
        event_filter.matches(
            create_event()
        )
        is False
    )


def test_match_type() -> None:
    """
    Deve casar
    tipo.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_type(
        EventType.GAIN_CHANGED
    )

    assert (
        event_filter.matches(
            create_event()
        )
        is True
    )


def test_match_severity() -> None:
    """
    Deve casar
    severidade.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_severity(
        EventSeverity.WARNING
    )

    assert (
        event_filter.matches(
            create_event()
        )
        is True
    )


def test_match_source() -> None:
    """
    Deve casar
    origem.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_source(
        "CH01"
    )

    assert (
        event_filter.matches(
            create_event()
        )
        is True
    )


def test_match_destination() -> None:
    """
    Deve casar
    destino.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_destination(
        "Mixer"
    )

    assert (
        event_filter.matches(
            create_event()
        )
        is True
    )


def test_match_target() -> None:
    """
    Deve casar
    alvo.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_target(
        "Gain"
    )

    assert (
        event_filter.matches(
            create_event()
        )
        is True
    )


def test_match_all_filters() -> None:
    """
    Deve casar
    todos os
    filtros.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_category(
        EventCategory.CHANNEL
    )

    event_filter.add_type(
        EventType.GAIN_CHANGED
    )

    event_filter.add_severity(
        EventSeverity.WARNING
    )

    event_filter.add_source(
        "CH01"
    )

    event_filter.add_destination(
        "Mixer"
    )

    event_filter.add_target(
        "Gain"
    )

    assert (
        event_filter.matches(
            create_event()
        )
        is True
    )


def test_not_match_source() -> None:
    """
    Não deve casar
    origem.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_source(
        "CH99"
    )

    assert (
        event_filter.matches(
            create_event()
        )
        is False
    )


def test_not_match_destination() -> None:
    """
    Não deve casar
    destino.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_destination(
        "Console"
    )

    assert (
        event_filter.matches(
            create_event()
        )
        is False
    )


def test_not_match_target() -> None:
    """
    Não deve casar
    alvo.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_target(
        "Mute"
    )

    assert (
        event_filter.matches(
            create_event()
        )
        is False
    )


def test_filter_not_empty() -> None:
    """
    Deve indicar
    que possui
    filtros.
    """

    event_filter = (
        EventFilter()
    )

    event_filter.add_type(
        EventType.GAIN_CHANGED
    )

    assert (
        event_filter.is_empty
        is False
    )


