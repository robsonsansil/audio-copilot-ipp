"""
Audio Copilot

Device Discovery Engine

Tests for ConnectionStatistics.
"""

from src.discovery.connection.connection_statistics import (
    ConnectionStatistics,
)


def test_default_values():
    statistics = ConnectionStatistics()

    assert statistics.connection_attempts == 0
    assert statistics.connected == 0
    assert statistics.disconnected == 0
    assert statistics.failed == 0


def test_success_rate():
    statistics = ConnectionStatistics(
        connection_attempts=10,
        connected=8,
    )

    assert statistics.success_rate() == 0.8


def test_success_rate_zero():
    statistics = ConnectionStatistics()

    assert statistics.success_rate() == 0.0


def test_failure_rate():
    statistics = ConnectionStatistics(
        connection_attempts=10,
        failed=2,
    )

    assert statistics.failure_rate() == 0.2


def test_failure_rate_zero():
    statistics = ConnectionStatistics()

    assert statistics.failure_rate() == 0.0


def test_disconnection_rate():
    statistics = ConnectionStatistics(
        connection_attempts=10,
        disconnected=3,
    )

    assert statistics.disconnection_rate() == 0.3


def test_disconnection_rate_zero():
    statistics = ConnectionStatistics()

    assert statistics.disconnection_rate() == 0.0


def test_repr():
    statistics = ConnectionStatistics(
        connection_attempts=10,
        connected=8,
        disconnected=1,
        failed=1,
    )

    expected = (
        "ConnectionStatistics("
        "connection_attempts=10, "
        "connected=8, "
        "disconnected=1, "
        "failed=1)"
    )

    assert repr(statistics) == expected

