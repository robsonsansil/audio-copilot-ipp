"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Reconnect monitor.
"""

from src.official_drivers.behringer.health.reconnect_monitor import (
    BehringerReconnectMonitor,
)


def test_default_values() -> None:
    """
    Deve iniciar com os valores padrão.
    """

    monitor = BehringerReconnectMonitor()

    assert monitor.reconnecting is False
    assert monitor.attempts == 0
    assert monitor.successful_reconnects == 0
    assert monitor.failed_reconnects == 0
    assert monitor.last_attempt is None
    assert monitor.last_success is None
    assert monitor.success_rate == 0.0
    assert monitor.failure_rate == 0.0
    assert monitor.is_reconnecting is False


def test_start_reconnect() -> None:
    """
    Deve iniciar uma tentativa de reconexão.
    """

    monitor = BehringerReconnectMonitor()

    monitor.start()

    assert monitor.reconnecting is True
    assert monitor.attempts == 1
    assert monitor.last_attempt is not None
    assert monitor.is_reconnecting is True


def test_multiple_attempts() -> None:
    """
    Deve contabilizar múltiplas tentativas.
    """

    monitor = BehringerReconnectMonitor()

    monitor.start()
    monitor.failure()
    monitor.start()

    assert monitor.attempts == 2
    assert monitor.failed_reconnects == 1
    assert monitor.reconnecting is True


def test_success() -> None:
    """
    Deve registrar uma reconexão bem-sucedida.
    """

    monitor = BehringerReconnectMonitor()

    monitor.start()
    monitor.success()

    assert monitor.reconnecting is False
    assert monitor.successful_reconnects == 1
    assert monitor.last_success is not None


def test_failure() -> None:
    """
    Deve registrar uma tentativa sem sucesso.
    """

    monitor = BehringerReconnectMonitor()

    monitor.start()
    monitor.failure()

    assert monitor.reconnecting is False
    assert monitor.failed_reconnects == 1


def test_success_rate() -> None:
    """
    Deve calcular corretamente a taxa de sucesso.
    """

    monitor = BehringerReconnectMonitor()

    monitor.start()
    monitor.success()

    monitor.start()
    monitor.failure()

    monitor.start()
    monitor.success()

    assert monitor.attempts == 3
    assert monitor.successful_reconnects == 2
    assert monitor.failed_reconnects == 1
    assert monitor.success_rate == (2 / 3) * 100.0


def test_failure_rate() -> None:
    """
    Deve calcular corretamente a taxa de falha.
    """

    monitor = BehringerReconnectMonitor()

    monitor.start()
    monitor.failure()

    monitor.start()
    monitor.failure()

    monitor.start()
    monitor.success()

    assert monitor.failure_rate == (2 / 3) * 100.0


def test_rates_without_attempts() -> None:
    """
    Deve retornar 0% quando não houver tentativas.
    """

    monitor = BehringerReconnectMonitor()

    assert monitor.success_rate == 0.0
    assert monitor.failure_rate == 0.0


def test_reset() -> None:
    """
    Deve reiniciar todas as estatísticas.
    """

    monitor = BehringerReconnectMonitor()

    monitor.start()
    monitor.success()

    monitor.reset()

    assert monitor.reconnecting is False
    assert monitor.attempts == 0
    assert monitor.successful_reconnects == 0
    assert monitor.failed_reconnects == 0
    assert monitor.last_attempt is None
    assert monitor.last_success is None
    assert monitor.success_rate == 0.0
    assert monitor.failure_rate == 0.0


def test_repr_contains_main_information() -> None:
    """
    Deve gerar uma representação textual útil.
    """

    monitor = BehringerReconnectMonitor()

    monitor.start()

    representation = repr(monitor)

    assert "BehringerReconnectMonitor" in representation
    assert "attempts=1" in representation
    assert "successes=0" in representation
    assert "failures=0" in representation
    assert "reconnecting=True" in representation
