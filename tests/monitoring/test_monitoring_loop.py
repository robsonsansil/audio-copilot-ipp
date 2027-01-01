"""
Audio Copilot

Testes do
MonitoringLoop.
"""

from monitoring.monitoring_configuration import (
    MonitoringConfiguration,
)

from monitoring.monitoring_loop import (
    MonitoringLoop,
)

from monitoring.monitoring_scheduler import (
    MonitoringScheduler,
)

from monitoring.monitoring_state import (
    MonitoringState,
)

from monitoring.monitoring_status import (
    MonitoringStatus,
)


def create_loop() -> MonitoringLoop:
    """
    Cria um loop de
    monitoramento
    válido.
    """

    configuration = (
        MonitoringConfiguration()
    )

    scheduler = (
        MonitoringScheduler(
            configuration,
        )
    )

    status = (
        MonitoringStatus()
    )

    return MonitoringLoop(
        scheduler,
        status,
    )


def test_start() -> None:
    """
    Deve iniciar o
    monitoramento.
    """

    loop = (
        create_loop()
    )

    loop.start()

    assert (
        loop.status.running
        is True
    )

    assert (
        loop.status.state
        == MonitoringState.RUNNING
    )

    assert (
        loop.status.started_at
        is not None
    )


def test_stop() -> None:
    """
    Deve finalizar o
    monitoramento.
    """

    loop = (
        create_loop()
    )

    loop.start()

    loop.stop()

    assert (
        loop.status.running
        is False
    )

    assert (
        loop.status.state
        == MonitoringState.STOPPED
    )

    assert (
        loop.status.stopped_at
        is not None
    )


def test_execute_cycle() -> None:
    """
    Deve executar um
    ciclo de
    monitoramento.
    """

    loop = (
        create_loop()
    )

    loop.execute_cycle()

    assert (
        loop.status.cycle_count
        == 1
    )

    assert (
        loop.status.last_cycle
        is not None
    )


def test_multiple_cycles() -> None:
    """
    Deve executar
    vários ciclos.
    """

    loop = (
        create_loop()
    )

    for _ in range(10):

        loop.execute_cycle()

    assert (
        loop.status.cycle_count
        == 10
    )


def test_status_property() -> None:
    """
    Deve retornar o
    estado atual.
    """

    loop = (
        create_loop()
    )

    assert isinstance(
        loop.status,
        MonitoringStatus,
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    loop = (
        create_loop()
    )

    assert isinstance(
        loop,
        MonitoringLoop,
    )


