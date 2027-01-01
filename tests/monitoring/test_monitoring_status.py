"""
Audio Copilot

Testes da
MonitoringStatus.
"""

from monitoring.monitoring_state import (
    MonitoringState,
)

from monitoring.monitoring_status import (
    MonitoringStatus,
)


def test_default_state() -> None:
    """
    Deve iniciar no
    estado STOPPED.
    """

    status = MonitoringStatus()

    assert (
        status.state
        == MonitoringState.STOPPED
    )


def test_default_running() -> None:
    """
    Deve iniciar
    desligado.
    """

    status = MonitoringStatus()

    assert (
        status.running
        is False
    )


def test_default_cycle_count() -> None:
    """
    Deve iniciar sem
    ciclos executados.
    """

    status = MonitoringStatus()

    assert (
        status.cycle_count
        == 0
    )


def test_default_reconnect_count() -> None:
    """
    Deve iniciar sem
    reconexões.
    """

    status = MonitoringStatus()

    assert (
        status.reconnect_count
        == 0
    )


def test_default_last_cycle() -> None:
    """
    Não deve possuir
    último ciclo.
    """

    status = MonitoringStatus()

    assert (
        status.last_cycle
        is None
    )


def test_default_last_heartbeat() -> None:
    """
    Não deve possuir
    heartbeat.
    """

    status = MonitoringStatus()

    assert (
        status.last_heartbeat
        is None
    )


def test_default_started_at() -> None:
    """
    Não deve possuir
    horário de início.
    """

    status = MonitoringStatus()

    assert (
        status.started_at
        is None
    )


def test_default_stopped_at() -> None:
    """
    Não deve possuir
    horário de parada.
    """

    status = MonitoringStatus()

    assert (
        status.stopped_at
        is None
    )


def test_default_last_error() -> None:
    """
    Não deve possuir
    erro registrado.
    """

    status = MonitoringStatus()

    assert (
        status.last_error
        is None
    )


def test_default_metadata() -> None:
    """
    Deve iniciar com
    metadados vazios.
    """

    status = MonitoringStatus()

    assert (
        status.metadata
        == {}
    )


def test_custom_values() -> None:
    """
    Deve permitir
    valores
    personalizados.
    """

    metadata = {
        "console": "Ui24R",
    }

    status = MonitoringStatus(
        state=MonitoringState.RUNNING,
        running=True,
        cycle_count=25,
        reconnect_count=2,
        last_error="Erro",
        metadata=metadata,
    )

    assert (
        status.state
        == MonitoringState.RUNNING
    )

    assert (
        status.running
        is True
    )

    assert (
        status.cycle_count
        == 25
    )

    assert (
        status.reconnect_count
        == 2
    )

    assert (
        status.last_error
        == "Erro"
    )

    assert (
        status.metadata
        == metadata
    )


def test_change_state() -> None:
    """
    Deve permitir
    alterar os
    estados do
    monitoramento.
    """

    status = MonitoringStatus()

    status.state = (
        MonitoringState.INITIALIZING
    )

    assert (
        status.state
        == MonitoringState.INITIALIZING
    )

    status.state = (
        MonitoringState.RUNNING
    )

    assert (
        status.state
        == MonitoringState.RUNNING
    )

    status.state = (
        MonitoringState.RECONNECTING
    )

    assert (
        status.state
        == MonitoringState.RECONNECTING
    )

    status.state = (
        MonitoringState.STOPPING
    )

    assert (
        status.state
        == MonitoringState.STOPPING
    )

    status.state = (
        MonitoringState.STOPPED
    )

    assert (
        status.state
        == MonitoringState.STOPPED
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    status = MonitoringStatus()

    assert isinstance(
        status,
        MonitoringStatus,
    )


