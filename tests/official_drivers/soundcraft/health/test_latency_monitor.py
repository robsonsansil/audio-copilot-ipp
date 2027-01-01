"""
Tests for Latency Monitor.
"""

from src.official_drivers.soundcraft.health.latency_monitor import (
    LatencyMonitor,
)


def test_should_create_monitor() -> None:
    monitor = LatencyMonitor()

    assert monitor.samples == ()
    assert monitor.count() == 0
    assert monitor.average == 0.0
    assert monitor.minimum == 0.0
    assert monitor.maximum == 0.0


def test_register_should_store_latency() -> None:
    monitor = LatencyMonitor()

    monitor.register(5.5)

    assert monitor.samples == (5.5,)
    assert monitor.count() == 1


def test_average_should_return_mean_value() -> None:
    monitor = LatencyMonitor()

    monitor.register(10.0)
    monitor.register(20.0)
    monitor.register(30.0)

    assert monitor.average == 20.0


def test_minimum_should_return_smallest_value() -> None:
    monitor = LatencyMonitor()

    monitor.register(8.5)
    monitor.register(2.0)
    monitor.register(5.0)

    assert monitor.minimum == 2.0


def test_maximum_should_return_largest_value() -> None:
    monitor = LatencyMonitor()

    monitor.register(8.5)
    monitor.register(2.0)
    monitor.register(15.0)

    assert monitor.maximum == 15.0


def test_clear_should_remove_all_samples() -> None:
    monitor = LatencyMonitor()

    monitor.register(10.0)
    monitor.register(20.0)

    monitor.clear()

    assert monitor.samples == ()
    assert monitor.count() == 0
    assert monitor.average == 0.0


def test_reset_should_restore_initial_state() -> None:
    monitor = LatencyMonitor()

    monitor.register(1.0)
    monitor.register(2.0)

    monitor.reset()

    assert monitor.samples == ()
    assert monitor.count() == 0
    assert monitor.average == 0.0
    assert monitor.minimum == 0.0
    assert monitor.maximum == 0.0


def test_repr_should_contain_main_information() -> None:
    monitor = LatencyMonitor()

    monitor.register(10.0)
    monitor.register(20.0)

    representation = repr(monitor)

    assert "LatencyMonitor" in representation
    assert "samples=2" in representation
    assert "average=15.0" in representation
