"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Heartbeat monitor.
"""

from datetime import datetime, timedelta

from src.official_drivers.behringer.health.heartbeat_monitor import (
    BehringerHeartbeatMonitor,
)


def test_default_values() -> None:
    """
    Deve iniciar com os valores padrão.
    """

    monitor = BehringerHeartbeatMonitor()

    assert monitor.timeout_seconds == 10.0
    assert monitor.monitoring is False
    assert monitor.last_heartbeat is None


def test_start_monitoring() -> None:
    """
    Deve iniciar o monitoramento.
    """

    monitor = BehringerHeartbeatMonitor()

    monitor.start()

    assert monitor.monitoring is True
    assert isinstance(monitor.last_heartbeat, datetime)


def test_stop_monitoring() -> None:
    """
    Deve interromper o monitoramento.
    """

    monitor = BehringerHeartbeatMonitor()

    monitor.start()
    monitor.stop()

    assert monitor.monitoring is False


def test_heartbeat_updates_timestamp() -> None:
    """
    Deve atualizar o instante do último heartbeat.
    """

    monitor = BehringerHeartbeatMonitor()

    monitor.heartbeat()

    assert isinstance(monitor.last_heartbeat, datetime)


def test_has_timed_out_returns_false_when_not_monitoring() -> None:
    """
    Não deve haver timeout quando o monitor não estiver ativo.
    """

    monitor = BehringerHeartbeatMonitor()

    assert monitor.has_timed_out() is False


def test_has_timed_out_returns_true_without_heartbeat() -> None:
    """
    Deve indicar timeout quando não existe heartbeat após o
    início do monitoramento.
    """

    monitor = BehringerHeartbeatMonitor()

    monitor.monitoring = True
    monitor.last_heartbeat = None

    assert monitor.has_timed_out() is True


def test_has_timed_out_returns_false_with_recent_heartbeat() -> None:
    """
    Não deve indicar timeout para heartbeat recente.
    """

    monitor = BehringerHeartbeatMonitor()

    monitor.monitoring = True
    monitor.last_heartbeat = datetime.now()

    assert monitor.has_timed_out() is False


def test_has_timed_out_returns_true_with_old_heartbeat() -> None:
    """
    Deve indicar timeout quando o heartbeat é antigo.
    """

    monitor = BehringerHeartbeatMonitor()

    monitor.monitoring = True
    monitor.last_heartbeat = (
        datetime.now()
        - timedelta(seconds=11)
    )

    assert monitor.has_timed_out() is True


def test_reset_restores_initial_state() -> None:
    """
    Deve restaurar o estado inicial do monitor.
    """

    monitor = BehringerHeartbeatMonitor()

    monitor.start()
    monitor.reset()

    assert monitor.monitoring is False
    assert monitor.last_heartbeat is None
