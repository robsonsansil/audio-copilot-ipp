"""
Testes do
MonitorDestinationType.
"""

from monitoring.monitor_destination_type import (
    MonitorDestinationType,
)


def test_monitor() -> None:
    """
    Deve possuir o tipo
    Monitor.
    """

    assert (
        MonitorDestinationType.PASTOR_MONITOR.value
        == "Monitor Pastor"
    )


def test_in_ear_individual() -> None:
    """
    Deve possuir o tipo
    In-Ear Individual.
    """

    assert (
        MonitorDestinationType.IN_EAR_INDIVIDUAL.value
        == "In-ear Individual"
    )


def test_in_ear_shared() -> None:
    """
    Deve possuir o tipo
    In-Ear Compartilhado.
    """

    assert (
        MonitorDestinationType.IN_EAR_SHARED.value
        == "In-ear Compartilhado"
    )


def test_side_fill() -> None:
    """
    Deve possuir o tipo
    Side Fill.
    """

    assert (
        MonitorDestinationType.SIDE_FILL.value
        == "Side Fill"
    )


def test_cue_monitor() -> None:
    """
    Deve possuir o tipo
    Cue Monitor.
    """

    assert (
        MonitorDestinationType.CUE_MONITOR.value
        == "Cue Monitor"
    )


def test_unique_values() -> None:
    """
    Não deve possuir
    valores duplicados.
    """

    values = [
        item.value
        for item
        in MonitorDestinationType
    ]

    assert (
        len(values)
        == len(set(values))
    )


def test_total_types() -> None:
    """
    Deve possuir cinco
    tipos cadastrados.
    """

    assert (
        len(
            MonitorDestinationType
        )
        == 8
    )



