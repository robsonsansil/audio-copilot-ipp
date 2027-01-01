"""
Audio Copilot

Testes da
MonitoringState.
"""

from monitoring.monitoring_state import (
    MonitoringState,
)


def test_stopped_value() -> None:
    """
    Deve possuir o
    valor stopped.
    """

    assert (
        MonitoringState.STOPPED
        == "stopped"
    )


def test_initializing_value() -> None:
    """
    Deve possuir o
    valor initializing.
    """

    assert (
        MonitoringState.INITIALIZING
        == "initializing"
    )


def test_running_value() -> None:
    """
    Deve possuir o
    valor running.
    """

    assert (
        MonitoringState.RUNNING
        == "running"
    )


def test_paused_value() -> None:
    """
    Deve possuir o
    valor paused.
    """

    assert (
        MonitoringState.PAUSED
        == "paused"
    )


def test_reconnecting_value() -> None:
    """
    Deve possuir o
    valor reconnecting.
    """

    assert (
        MonitoringState.RECONNECTING
        == "reconnecting"
    )


def test_stopping_value() -> None:
    """
    Deve possuir o
    valor stopping.
    """

    assert (
        MonitoringState.STOPPING
        == "stopping"
    )


def test_error_value() -> None:
    """
    Deve possuir o
    valor error.
    """

    assert (
        MonitoringState.ERROR
        == "error"
    )


def test_total_states() -> None:
    """
    Deve possuir
    sete estados.
    """

    assert (
        len(
            MonitoringState,
        )
        == 7
    )


def test_unique_values() -> None:
    """
    Todos os estados
    devem possuir
    valores únicos.
    """

    values = {
        state.value
        for state in MonitoringState
    }

    assert (
        len(values)
        == len(MonitoringState)
    )


def test_is_str_enum() -> None:
    """
    Os estados devem
    comportar-se como
    string.
    """

    assert isinstance(
        MonitoringState.RUNNING,
        str,
    )


def test_string_conversion() -> None:
    """
    Deve converter
    corretamente para
    string.
    """

    assert (
        str(
            MonitoringState.RUNNING,
        )
        == "running"
    )


def test_enum_lookup() -> None:
    """
    Deve localizar
    estados pelo
    valor.
    """

    assert (
        MonitoringState(
            "running",
        )
        is MonitoringState.RUNNING
    )

    assert (
        MonitoringState(
            "stopped",
        )
        is MonitoringState.STOPPED
    )


