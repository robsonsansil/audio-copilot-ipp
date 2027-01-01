"""
Audio Copilot

Testes do
LifecycleManager.
"""

from monitoring.lifecycle_manager import (
    LifecycleManager,
)

from monitoring.monitoring_state import (
    MonitoringState,
)

from monitoring.monitoring_status import (
    MonitoringStatus,
)


def test_create_lifecycle_manager() -> None:
    """
    Deve criar uma
    instância válida.
    """

    status = MonitoringStatus()

    manager = LifecycleManager(
        status,
    )

    assert isinstance(
        manager,
        LifecycleManager,
    )


def test_status_property() -> None:
    """
    Deve retornar o
    MonitoringStatus.
    """

    status = MonitoringStatus()

    manager = LifecycleManager(
        status,
    )

    assert (
        manager.status
        is status
    )


def test_initialize() -> None:
    """
    Deve alterar o
    estado para
    INITIALIZING.
    """

    status = MonitoringStatus()

    manager = LifecycleManager(
        status,
    )

    manager.initialize()

    assert (
        status.state
        == MonitoringState.INITIALIZING
    )


def test_start() -> None:
    """
    Deve iniciar o
    monitoramento.
    """

    status = MonitoringStatus()

    manager = LifecycleManager(
        status,
    )

    manager.start()

    assert (
        status.state
        == MonitoringState.RUNNING
    )

    assert (
        status.running
        is True
    )


def test_stop() -> None:
    """
    Deve finalizar o
    monitoramento.
    """

    status = MonitoringStatus()

    manager = LifecycleManager(
        status,
    )

    manager.start()

    manager.stop()

    assert (
        status.state
        == MonitoringState.STOPPED
    )

    assert (
        status.running
        is False
    )


def test_pause() -> None:
    """
    Deve pausar o
    monitoramento.
    """

    status = MonitoringStatus()

    manager = LifecycleManager(
        status,
    )

    manager.pause()

    assert (
        status.state
        == MonitoringState.PAUSED
    )


def test_resume() -> None:
    """
    Deve retomar o
    monitoramento.
    """

    status = MonitoringStatus()

    manager = LifecycleManager(
        status,
    )

    manager.resume()

    assert (
        status.state
        == MonitoringState.RUNNING
    )


def test_reconnect() -> None:
    """
    Deve entrar em
    modo de
    reconexão.
    """

    status = MonitoringStatus()

    manager = LifecycleManager(
        status,
    )

    manager.reconnect()

    assert (
        status.state
        == MonitoringState.RECONNECTING
    )

    assert (
        status.reconnect_count
        == 1
    )


def test_fail() -> None:
    """
    Deve registrar
    uma falha.
    """

    status = MonitoringStatus()

    manager = LifecycleManager(
        status,
    )

    manager.fail(
        "Erro de comunicação.",
    )

    assert (
        status.state
        == MonitoringState.ERROR
    )

    assert (
        status.last_error
        == "Erro de comunicação."
    )


def test_reset() -> None:
    """
    Deve restaurar o
    estado inicial.
    """

    status = MonitoringStatus()

    manager = LifecycleManager(
        status,
    )

    manager.start()

    manager.fail(
        "Erro.",
    )

    manager.reset()

    assert (
        status.state
        == MonitoringState.STOPPED
    )

    assert (
        status.running
        is False
    )

    assert (
        status.cycle_count
        == 0
    )

    assert (
        status.reconnect_count
        == 0
    )

    assert (
        status.last_error
        is None
    )


