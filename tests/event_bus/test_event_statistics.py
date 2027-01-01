"""
Testes do
EventStatistics.
"""

from event_bus.event import (
    Event,
)
from event_bus.event_category import (
    EventCategory,
)
from event_bus.event_history import (
    EventHistory,
)
from event_bus.event_severity import (
    EventSeverity,
)
from event_bus.event_statistics import (
    EventStatistics,
)
from event_bus.event_type import (
    EventType,
)


def create_event(
    severity: EventSeverity,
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
        severity=severity,
    )


def test_create_statistics() -> None:
    """
    Deve criar
    estatísticas.
    """

    history = (
        EventHistory()
    )

    statistics = (
        EventStatistics(
            history
        )
    )

    assert (
        statistics.total_events
        == 0
    )


def test_has_events_false() -> None:
    """
    Sem eventos.
    """

    statistics = (
        EventStatistics(
            EventHistory()
        )
    )

    assert (
        statistics.has_events
        is False
    )


def test_has_events_true() -> None:
    """
    Com eventos.
    """

    history = (
        EventHistory()
    )

    history.add(
        create_event(
            EventSeverity.INFO
        )
    )

    statistics = (
        EventStatistics(
            history
        )
    )

    assert (
        statistics.has_events
        is True
    )


def test_total_events() -> None:
    """
    Conta eventos.
    """

    history = (
        EventHistory()
    )

    history.add(
        create_event(
            EventSeverity.INFO
        )
    )

    history.add(
        create_event(
            EventSeverity.WARNING
        )
    )

    statistics = (
        EventStatistics(
            history
        )
    )

    assert (
        statistics.total_events
        == 2
    )


def test_total_info() -> None:
    """
    Conta INFO.
    """

    history = (
        EventHistory()
    )

    history.add(
        create_event(
            EventSeverity.INFO
        )
    )

    history.add(
        create_event(
            EventSeverity.INFO
        )
    )

    history.add(
        create_event(
            EventSeverity.ERROR
        )
    )

    statistics = (
        EventStatistics(
            history
        )
    )

    assert (
        statistics.total_info
        == 2
    )


def test_total_warning() -> None:
    """
    Conta WARNING.
    """

    history = (
        EventHistory()
    )

    history.add(
        create_event(
            EventSeverity.WARNING
        )
    )

    history.add(
        create_event(
            EventSeverity.WARNING
        )
    )

    history.add(
        create_event(
            EventSeverity.INFO
        )
    )

    statistics = (
        EventStatistics(
            history
        )
    )

    assert (
        statistics.total_warning
        == 2
    )


def test_total_error() -> None:
    """
    Conta ERROR.
    """

    history = (
        EventHistory()
    )

    history.add(
        create_event(
            EventSeverity.ERROR
        )
    )

    history.add(
        create_event(
            EventSeverity.ERROR
        )
    )

    history.add(
        create_event(
            EventSeverity.INFO
        )
    )

    statistics = (
        EventStatistics(
            history
        )
    )

    assert (
        statistics.total_error
        == 2
    )


def test_total_critical() -> None:
    """
    Conta
    CRITICAL.
    """

    history = (
        EventHistory()
    )

    history.add(
        create_event(
            EventSeverity.CRITICAL
        )
    )

    history.add(
        create_event(
            EventSeverity.CRITICAL
        )
    )

    history.add(
        create_event(
            EventSeverity.WARNING
        )
    )

    statistics = (
        EventStatistics(
            history
        )
    )

    assert (
        statistics.total_critical
        == 2
    )


def test_clear() -> None:
    """
    Limpa o
    histórico.
    """

    history = (
        EventHistory()
    )

    history.add(
        create_event(
            EventSeverity.INFO
        )
    )

    statistics = (
        EventStatistics(
            history
        )
    )

    statistics.clear()

    assert (
        statistics.total_events
        == 0
    )

    assert (
        statistics.has_events
        is False
    )


def test_all_levels() -> None:
    """
    Conta todos os
    níveis.
    """

    history = (
        EventHistory()
    )

    history.add(
        create_event(
            EventSeverity.INFO
        )
    )

    history.add(
        create_event(
            EventSeverity.WARNING
        )
    )

    history.add(
        create_event(
            EventSeverity.ERROR
        )
    )

    history.add(
        create_event(
            EventSeverity.CRITICAL
        )
    )

    statistics = (
        EventStatistics(
            history
        )
    )

    assert (
        statistics.total_events
        == 4
    )

    assert (
        statistics.total_info
        == 1
    )

    assert (
        statistics.total_warning
        == 1
    )

    assert (
        statistics.total_error
        == 1
    )

    assert (
        statistics.total_critical
        == 1
    )


def test_empty_counts() -> None:
    """
    Histórico vazio
    possui todas as
    contagens em
    zero.
    """

    statistics = (
        EventStatistics(
            EventHistory()
        )
    )

    assert (
        statistics.total_info
        == 0
    )

    assert (
        statistics.total_warning
        == 0
    )

    assert (
        statistics.total_error
        == 0
    )

    assert (
        statistics.total_critical
        == 0
    )


