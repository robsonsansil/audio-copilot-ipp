"""
Audio Copilot

Testes do
Heartbeat.
"""

from monitoring.heartbeat import (
    Heartbeat,
)

from monitoring.monitoring_status import (
    MonitoringStatus,
)


def test_update() -> None:
    """
    Deve atualizar o
    último heartbeat.
    """

    status = (
        MonitoringStatus()
    )

    heartbeat = (
        Heartbeat(
            status,
        )
    )

    assert (
        status.last_heartbeat
        is None
    )

    heartbeat.update()

    assert (
        status.last_heartbeat
        is not None
    )


def test_multiple_updates() -> None:
    """
    Deve permitir
    múltiplas
    atualizações.
    """

    status = (
        MonitoringStatus()
    )

    heartbeat = (
        Heartbeat(
            status,
        )
    )

    heartbeat.update()

    first = (
        status.last_heartbeat
    )

    heartbeat.update()

    second = (
        status.last_heartbeat
    )

    assert (
        second
        >= first
    )


def test_status_property() -> None:
    """
    Deve retornar o
    estado atual do
    monitoramento.
    """

    status = (
        MonitoringStatus()
    )

    heartbeat = (
        Heartbeat(
            status,
        )
    )

    assert (
        heartbeat.status
        is status
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    heartbeat = (
        Heartbeat(
            MonitoringStatus(),
        )
    )

    assert isinstance(
        heartbeat,
        Heartbeat,
    )


