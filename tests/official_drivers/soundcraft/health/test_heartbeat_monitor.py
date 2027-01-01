"""
Tests for Heartbeat Monitor.
"""

from datetime import datetime
from time import sleep

from src.official_drivers.soundcraft.health.heartbeat_monitor import (
    HeartbeatMonitor,
)


def test_should_create_monitor() -> None:
    monitor = HeartbeatMonitor()

    assert monitor.timeout == HeartbeatMonitor.DEFAULT_TIMEOUT
    assert monitor.running is False
    assert monitor.last_heartbeat is None


def test_should_create_monitor_with_custom_timeout() -> None:
    monitor = HeartbeatMonitor(timeout=10.0)

    assert monitor.timeout == 10.0


def test_start_should_enable_monitor() -> None:
    monitor = HeartbeatMonitor()

    monitor.start()

    assert monitor.running is True
    assert isinstance(monitor.last_heartbeat, datetime)


def test_stop_should_disable_monitor() -> None:
    monitor = HeartbeatMonitor()

    monitor.start()
    monitor.stop()

    assert monitor.running is False


def test_heartbeat_should_update_last_heartbeat() -> None:
    monitor = HeartbeatMonitor()

    monitor.start()
    first = monitor.last_heartbeat

    sleep(0.01)

    monitor.heartbeat()
    second = monitor.last_heartbeat

    assert second is not None
    assert first is not None
    assert second > first


def test_timeout_expired_should_be_false_when_not_running() -> None:
    monitor = HeartbeatMonitor()

    assert monitor.timeout_expired() is False


def test_timeout_expired_should_be_true_when_running() -> None:
    monitor = HeartbeatMonitor()

    monitor.start()

    assert monitor.timeout_expired() is True


def test_reset_should_restore_initial_state() -> None:
    monitor = HeartbeatMonitor()

    monitor.start()
    monitor.reset()

    assert monitor.running is False
    assert monitor.last_heartbeat is None


def test_repr_should_contain_main_information() -> None:
    monitor = HeartbeatMonitor()

    representation = repr(monitor)

    assert "HeartbeatMonitor" in representation
    assert "running=False" in representation
    assert f"timeout={HeartbeatMonitor.DEFAULT_TIMEOUT}" in representation
