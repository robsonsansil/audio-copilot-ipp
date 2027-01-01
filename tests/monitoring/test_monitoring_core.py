"""
Audio Copilot

Testes do
MonitoringCore.
"""

from monitoring.heartbeat import (
    Heartbeat,
)

from monitoring.lifecycle_manager import (
    LifecycleManager,
)

from monitoring.monitoring_configuration import (
    MonitoringConfiguration,
)

from monitoring.monitoring_core import (
    MonitoringCore,
)

from monitoring.monitoring_loop import (
    MonitoringLoop,
)

from monitoring.monitoring_scheduler import (
    MonitoringScheduler,
)

from monitoring.monitoring_status import (
    MonitoringStatus,
)

from monitoring.watchdog import (
    Watchdog,
)


def test_create_monitoring_core() -> None:
    """
    Deve criar uma
    instância válida.
    """

    core = (
        MonitoringCore()
    )

    assert isinstance(
        core,
        MonitoringCore,
    )


def test_default_configuration() -> None:
    """
    Deve criar uma
    configuração
    padrão.
    """

    core = (
        MonitoringCore()
    )

    assert isinstance(
        core.configuration,
        MonitoringConfiguration,
    )


def test_status_property() -> None:
    """
    Deve retornar o
    MonitoringStatus.
    """

    core = (
        MonitoringCore()
    )

    assert isinstance(
        core.status,
        MonitoringStatus,
    )


def test_scheduler_property() -> None:
    """
    Deve retornar o
    MonitoringScheduler.
    """

    core = (
        MonitoringCore()
    )

    assert isinstance(
        core.scheduler,
        MonitoringScheduler,
    )


def test_loop_property() -> None:
    """
    Deve retornar o
    MonitoringLoop.
    """

    core = (
        MonitoringCore()
    )

    assert isinstance(
        core.loop,
        MonitoringLoop,
    )


def test_heartbeat_property() -> None:
    """
    Deve retornar o
    Heartbeat.
    """

    core = (
        MonitoringCore()
    )

    assert isinstance(
        core.heartbeat,
        Heartbeat,
    )


def test_watchdog_property() -> None:
    """
    Deve retornar o
    Watchdog.
    """

    core = (
        MonitoringCore()
    )

    assert isinstance(
        core.watchdog,
        Watchdog,
    )


def test_lifecycle_property() -> None:
    """
    Deve retornar o
    LifecycleManager.
    """

    core = (
        MonitoringCore()
    )

    assert isinstance(
        core.lifecycle,
        LifecycleManager,
    )


def test_initialize() -> None:
    """
    Deve delegar a
    inicialização.
    """

    core = (
        MonitoringCore()
    )

    core.initialize()

    assert (
        core.status.state.value
        == "initializing"
    )


def test_start() -> None:
    """
    Deve iniciar o
    monitoramento.
    """

    core = (
        MonitoringCore()
    )

    core.start()

    assert (
        core.status.running
        is True
    )


def test_stop() -> None:
    """
    Deve finalizar o
    monitoramento.
    """

    core = (
        MonitoringCore()
    )

    core.start()

    core.stop()

    assert (
        core.status.running
        is False
    )


def test_reconnect() -> None:
    """
    Deve entrar em
    modo de
    reconexão.
    """

    core = (
        MonitoringCore()
    )

    core.reconnect()

    assert (
        core.status.state.value
        == "reconnecting"
    )


def test_fail() -> None:
    """
    Deve registrar
    uma falha.
    """

    core = (
        MonitoringCore()
    )

    core.fail(
        "Erro",
    )

    assert (
        core.status.last_error
        == "Erro"
    )


def test_reset() -> None:
    """
    Deve restaurar o
    estado inicial.
    """

    core = (
        MonitoringCore()
    )

    core.start()

    core.reset()

    assert (
        core.status.running
        is False
    )

    assert (
        core.status.cycle_count
        == 0
    )

    assert (
        core.status.reconnect_count
        == 0
    )


