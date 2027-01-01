"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Latency monitor.
"""

from src.official_drivers.behringer.health.latency_monitor import (
    BehringerLatencyMonitor,
)


def test_default_values() -> None:
    """
    Deve iniciar com valores padrão.
    """

    monitor = BehringerLatencyMonitor()

    assert monitor.samples == []
    assert monitor.count == 0
    assert monitor.minimum_latency == 0.0
    assert monitor.maximum_latency == 0.0
    assert monitor.average_latency == 0.0


def test_record_single_sample() -> None:
    """
    Deve registrar uma amostra de latência.
    """

    monitor = BehringerLatencyMonitor()

    monitor.record(12.5)

    assert monitor.count == 1
    assert monitor.samples == [12.5]
    assert monitor.minimum_latency == 12.5
    assert monitor.maximum_latency == 12.5
    assert monitor.average_latency == 12.5


def test_record_multiple_samples() -> None:
    """
    Deve registrar múltiplas amostras.
    """

    monitor = BehringerLatencyMonitor()

    monitor.record(10.0)
    monitor.record(20.0)
    monitor.record(30.0)

    assert monitor.count == 3
    assert monitor.minimum_latency == 10.0
    assert monitor.maximum_latency == 30.0
    assert monitor.average_latency == 20.0


def test_record_converts_value_to_float() -> None:
    """
    Deve converter os valores registrados para float.
    """

    monitor = BehringerLatencyMonitor()

    monitor.record(15)

    assert monitor.samples == [15.0]
    assert isinstance(monitor.samples[0], float)


def test_clear_removes_all_samples() -> None:
    """
    Deve remover todas as amostras registradas.
    """

    monitor = BehringerLatencyMonitor()

    monitor.record(10.0)
    monitor.record(20.0)

    monitor.clear()

    assert monitor.samples == []
    assert monitor.count == 0
    assert monitor.minimum_latency == 0.0
    assert monitor.maximum_latency == 0.0
    assert monitor.average_latency == 0.0


def test_average_latency_with_decimal_values() -> None:
    """
    Deve calcular corretamente a média com valores decimais.
    """

    monitor = BehringerLatencyMonitor()

    monitor.record(5.5)
    monitor.record(6.5)
    monitor.record(8.0)

    assert monitor.average_latency == (5.5 + 6.5 + 8.0) / 3


def test_minimum_and_maximum_with_unsorted_values() -> None:
    """
    Deve identificar corretamente os valores mínimo e máximo.
    """

    monitor = BehringerLatencyMonitor()

    monitor.record(18.0)
    monitor.record(7.0)
    monitor.record(25.0)
    monitor.record(12.0)

    assert monitor.minimum_latency == 7.0
    assert monitor.maximum_latency == 25.0
