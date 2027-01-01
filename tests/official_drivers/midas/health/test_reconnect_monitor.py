"""
Audio Copilot

Official Driver Plugin
Midas

Reconnect monitor tests.
"""

from src.official_drivers.midas.health.reconnect_monitor import (
    MidasReconnectMonitor,
)


def test_register_attempt() -> None:
    """
    Deve registrar uma tentativa de reconexão.
    """

    monitor = MidasReconnectMonitor()

    monitor.register_attempt()

    assert monitor.attempts == 1


def test_register_success() -> None:
    """
    Deve registrar uma reconexão bem-sucedida.
    """

    monitor = MidasReconnectMonitor()

    monitor.register_attempt()
    monitor.register_success()

    assert monitor.connected is True
    assert monitor.last_success is True
    assert monitor.attempts == 0


def test_register_failure() -> None:
    """
    Deve registrar uma falha de reconexão.
    """

    monitor = MidasReconnectMonitor()

    monitor.register_failure()

    assert monitor.connected is False
    assert monitor.last_success is False


def test_can_retry() -> None:
    """
    Deve permitir nova tentativa quando o limite não foi
    atingido.
    """

    monitor = MidasReconnectMonitor(
        attempts=2,
        max_attempts=5,
    )

    assert monitor.can_retry() is True


def test_cannot_retry() -> None:
    """
    Não deve permitir nova tentativa quando o limite foi
    atingido.
    """

    monitor = MidasReconnectMonitor(
        attempts=5,
        max_attempts=5,
    )

    assert monitor.can_retry() is False


def test_reset() -> None:
    """
    Deve reiniciar o monitor.
    """

    monitor = MidasReconnectMonitor(
        attempts=3,
        connected=True,
        last_success=True,
    )

    monitor.reset()

    assert monitor.attempts == 0
    assert monitor.connected is False
    assert monitor.last_success is False


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    monitor = MidasReconnectMonitor(
        attempts=2,
        max_attempts=5,
        connected=True,
    )

    representation = repr(monitor)

    assert "MidasReconnectMonitor" in representation
    assert "attempts=2" in representation
    assert "max_attempts=5" in representation
    assert "connected=True" in representation
