"""
Audio Copilot

Testes do
MonitoringScheduler.
"""

from datetime import (
    datetime,
    timedelta,
)

from monitoring.monitoring_configuration import (
    MonitoringConfiguration,
)

from monitoring.monitoring_scheduler import (
    MonitoringScheduler,
)


def test_default_interval() -> None:
    """
    Deve utilizar o
    intervalo da
    configuração.
    """

    configuration = (
        MonitoringConfiguration()
    )

    scheduler = (
        MonitoringScheduler(
            configuration,
        )
    )

    assert (
        scheduler.interval
        == configuration.interval
    )


def test_custom_interval() -> None:
    """
    Deve utilizar um
    intervalo
    personalizado.
    """

    configuration = (
        MonitoringConfiguration(
            interval=0.250,
        )
    )

    scheduler = (
        MonitoringScheduler(
            configuration,
        )
    )

    assert (
        scheduler.interval
        == 0.250
    )


def test_next_cycle() -> None:
    """
    Deve calcular o
    próximo ciclo.
    """

    configuration = (
        MonitoringConfiguration(
            interval=0.100,
        )
    )

    scheduler = (
        MonitoringScheduler(
            configuration,
        )
    )

    now = datetime.now()

    next_cycle = (
        scheduler.next_cycle(
            now,
        )
    )

    assert (
        next_cycle
        == now
        + timedelta(
            seconds=0.100,
        )
    )


def test_multiple_cycles() -> None:
    """
    Deve calcular
    corretamente
    vários ciclos.
    """

    configuration = (
        MonitoringConfiguration(
            interval=1.500,
        )
    )

    scheduler = (
        MonitoringScheduler(
            configuration,
        )
    )

    now = datetime.now()

    cycle = now

    for _ in range(5):

        cycle = (
            scheduler.next_cycle(
                cycle,
            )
        )

    assert (
        cycle
        == now
        + timedelta(
            seconds=7.500,
        )
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    scheduler = (
        MonitoringScheduler(
            MonitoringConfiguration(),
        )
    )

    assert isinstance(
        scheduler,
        MonitoringScheduler,
    )


