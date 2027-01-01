"""
Audio Copilot

Official Driver Plugin
Soundcraft

Reconnect Monitor Tests.
"""

from src.official_drivers.soundcraft.health.reconnect_monitor import (
    ReconnectMonitor,
)


def test_initial_state() -> None:
    """
    Deve iniciar com todos os contadores zerados.
    """
    monitor = ReconnectMonitor()

    assert monitor.attempts == 0
    assert monitor.successful == 0
    assert monitor.failed == 0
    assert monitor.success_rate == 0.0


def test_register_success() -> None:
    """
    Deve registrar uma reconexão bem-sucedida.
    """
    monitor = ReconnectMonitor()

    monitor.register_success()

    assert monitor.attempts == 1
    assert monitor.successful == 1
    assert monitor.failed == 0
    assert monitor.success_rate == 100.0


def test_register_failure() -> None:
    """
    Deve registrar uma tentativa malsucedida.
    """
    monitor = ReconnectMonitor()

    monitor.register_failure()

    assert monitor.attempts == 1
    assert monitor.successful == 0
    assert monitor.failed == 1
    assert monitor.success_rate == 0.0


def test_success_rate_after_multiple_attempts() -> None:
    """
    Deve calcular corretamente a taxa de sucesso.
    """
    monitor = ReconnectMonitor()

    monitor.register_success()
    monitor.register_success()
    monitor.register_failure()
    monitor.register_failure()

    assert monitor.attempts == 4
    assert monitor.successful == 2
    assert monitor.failed == 2
    assert monitor.success_rate == 50.0


def test_reset() -> None:
    """
    Deve reiniciar completamente o monitor.
    """
    monitor = ReconnectMonitor()

    monitor.register_success()
    monitor.register_failure()

    monitor.reset()

    assert monitor.attempts == 0
    assert monitor.successful == 0
    assert monitor.failed == 0
    assert monitor.success_rate == 0.0


def test_repr() -> None:
    """
    Deve retornar uma representação textual válida.
    """
    monitor = ReconnectMonitor()

    representation = repr(monitor)

    assert "ReconnectMonitor" in representation
    assert "attempts=0" in representation
    assert "successful=0" in representation
    assert "failed=0" in representation
    assert "success_rate=0.00%" in representation
