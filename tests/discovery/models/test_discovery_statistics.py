"""
Tests

Device Discovery Engine

Discovery statistics model.
"""

from src.discovery.models.discovery_statistics import DiscoveryStatistics


def test_default_values():
    statistics = DiscoveryStatistics()

    assert statistics.scanned_devices == 0
    assert statistics.discovered_devices == 0
    assert statistics.identified_devices == 0
    assert statistics.connected_devices == 0
    assert statistics.failed_devices == 0


def test_success_rate():
    statistics = DiscoveryStatistics(
        scanned_devices=20,
        discovered_devices=15,
    )

    assert statistics.success_rate() == 0.75


def test_success_rate_zero():
    statistics = DiscoveryStatistics()

    assert statistics.success_rate() == 0.0


def test_failure_rate():
    statistics = DiscoveryStatistics(
        scanned_devices=20,
        failed_devices=5,
    )

    assert statistics.failure_rate() == 0.25


def test_failure_rate_zero():
    statistics = DiscoveryStatistics()

    assert statistics.failure_rate() == 0.0


def test_repr():
    statistics = DiscoveryStatistics(
        scanned_devices=30,
        discovered_devices=24,
        identified_devices=22,
        connected_devices=18,
        failed_devices=6,
    )

    assert repr(statistics) == (
        "DiscoveryStatistics("
        "scanned_devices=30, "
        "discovered_devices=24, "
        "identified_devices=22, "
        "connected_devices=18, "
        "failed_devices=6)"
    )

