"""
Audio Copilot

Official Driver Plugin
Midas

Heartbeat monitor tests.
"""

from src.official_drivers.midas.health.heartbeat_monitor import (
    MidasHeartbeatMonitor,
)


def create_monitor() -> MidasHeartbeatMonitor:
    """
    Cria um monitor de heartbeat para testes.
    """

    return MidasHeartbeatMonitor(
        timeout=5.0,
    )


def test_received() -> None:
    """
    Deve registrar o recebimento de um heartbeat.
    """

    monitor = create_monitor()

    monitor.received()

    assert monitor.heartbeat_received is True
    assert monitor.consecutive_failures == 0
    assert monitor.is_alive() is True


def test_missed() -> None:
    """
    Deve registrar a ausência de um heartbeat.
    """

    monitor = create_monitor()

    monitor.missed()

    assert monitor.heartbeat_received is False
    assert monitor.consecutive_failures == 1
    assert monitor.has_failures() is True


def test_reset() -> None:
    """
    Deve reiniciar o estado do monitor.
    """

    monitor = create_monitor()

    monitor.missed()
    monitor.missed()

    monitor.reset()

    assert monitor.heartbeat_received is False
    assert monitor.consecutive_failures == 0
    assert monitor.has_failures() is False


def test_is_alive() -> None:
    """
    Deve indicar que a console está respondendo.
    """

    monitor = create_monitor()

    monitor.received()

    assert monitor.is_alive() is True


def test_is_not_alive() -> None:
    """
    Deve indicar que a console não está respondendo.
    """

    monitor = create_monitor()

    assert monitor.is_alive() is False


def test_has_failures() -> None:
    """
    Deve indicar quando existem falhas consecutivas.
    """

    monitor = create_monitor()

    monitor.missed()

    assert monitor.has_failures() is True


def test_has_no_failures() -> None:
    """
    Deve indicar quando não existem falhas.
    """

    monitor = create_monitor()

    assert monitor.has_failures() is False


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    monitor = create_monitor()

    representation = repr(monitor)

    assert "MidasHeartbeatMonitor" in representation
    assert "alive=False" in representation
    assert "failures=0" in representation
    assert "timeout=5.0" in representation
