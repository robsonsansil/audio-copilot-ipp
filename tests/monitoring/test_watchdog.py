"""
Audio Copilot

Testes do
Watchdog.
"""

from monitoring.monitoring_state import (
    MonitoringState,
)

from monitoring.monitoring_status import (
    MonitoringStatus,
)

from monitoring.watchdog import (
    Watchdog,
)


def test_create_watchdog() -> None:
    """
    Deve criar uma
    instância válida.
    """

    status = MonitoringStatus()

    watchdog = Watchdog(
        status,
    )

    assert isinstance(
        watchdog,
        Watchdog,
    )


def test_status_property() -> None:
    """
    Deve retornar o
    MonitoringStatus.
    """

    status = MonitoringStatus()

    watchdog = Watchdog(
        status,
    )

    assert (
        watchdog.status
        is status
    )


def test_alive_when_running() -> None:
    """
    Deve indicar que o
    monitoramento está
    ativo.
    """

    status = MonitoringStatus()

    status.state = (
        MonitoringState.RUNNING
    )

    watchdog = Watchdog(
        status,
    )

    assert (
        watchdog.is_alive()
        is True
    )


def test_not_alive_when_stopped() -> None:
    """
    Deve indicar que o
    monitoramento não
    está ativo.
    """

    status = MonitoringStatus()

    watchdog = Watchdog(
        status,
    )

    assert (
        watchdog.is_alive()
        is False
    )


def test_status_type() -> None:
    """
    O status deve
    permanecer válido.
    """

    status = MonitoringStatus()

    watchdog = Watchdog(
        status,
    )

    assert isinstance(
        watchdog.status,
        MonitoringStatus,
    )


