"""
Testes para AllenHeathDiscoveryProtocol.
"""

from src.official_drivers.allen_heath.discovery.discovery_protocol import (
    AllenHeathDiscoveryProtocol,
)
from src.official_drivers.allen_heath.metadata import (
    ALLEN_HEATH_METADATA,
)


def test_should_create_protocol() -> None:
    protocol = AllenHeathDiscoveryProtocol()

    assert protocol is not None


def test_should_return_plugin_name() -> None:
    protocol = AllenHeathDiscoveryProtocol()

    assert protocol.plugin_name == ALLEN_HEATH_METADATA.plugin_name


def test_should_return_manufacturer() -> None:
    protocol = AllenHeathDiscoveryProtocol()

    assert protocol.manufacturer == ALLEN_HEATH_METADATA.manufacturer


def test_should_return_supported_families() -> None:
    protocol = AllenHeathDiscoveryProtocol()

    assert protocol.supported_families == (
        ALLEN_HEATH_METADATA.supported_families
    )


def test_should_return_supported_models() -> None:
    protocol = AllenHeathDiscoveryProtocol()

    assert protocol.supported_models == (
        ALLEN_HEATH_METADATA.supported_models
    )


def test_should_have_repr() -> None:
    protocol = AllenHeathDiscoveryProtocol()

    text = repr(protocol)

    assert protocol.__class__.__name__ in text
