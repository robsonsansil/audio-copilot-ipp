"""
Testes para AllenHeathDiscoveryService.
"""

from src.official_drivers.allen_heath.discovery.discovery_service import (
    AllenHeathDiscoveryService,
)
from src.official_drivers.allen_heath.metadata import (
    ALLEN_HEATH_METADATA,
)


def test_should_create_service() -> None:
    service = AllenHeathDiscoveryService()

    assert service is not None


def test_should_return_plugin_name() -> None:
    service = AllenHeathDiscoveryService()

    assert service.plugin_name == ALLEN_HEATH_METADATA.plugin_name


def test_should_return_manufacturer() -> None:
    service = AllenHeathDiscoveryService()

    assert service.manufacturer == ALLEN_HEATH_METADATA.manufacturer


def test_should_start_stopped() -> None:
    service = AllenHeathDiscoveryService()

    assert service.running is False


def test_should_start() -> None:
    service = AllenHeathDiscoveryService()

    service.start()

    assert service.running is True


def test_should_stop() -> None:
    service = AllenHeathDiscoveryService()

    service.start()
    service.stop()

    assert service.running is False


def test_should_have_expected_repr() -> None:
    service = AllenHeathDiscoveryService()

    text = repr(service)

    assert service.__class__.__name__ in text
    assert ALLEN_HEATH_METADATA.manufacturer in text
    assert str(service.running) in text
