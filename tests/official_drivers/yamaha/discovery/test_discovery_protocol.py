"""
Tests for Yamaha DiscoveryProtocol.
"""

from src.official_drivers.yamaha.constants import (
    DEFAULT_PROTOCOL,
    MANUFACTURER,
)
from src.official_drivers.yamaha.discovery.discovery_protocol import (
    DiscoveryProtocol,
)


def test_default_values():
    """
    Deve criar o protocolo com os valores padrÃ£o.
    """

    protocol = DiscoveryProtocol()

    assert protocol.manufacturer == MANUFACTURER
    assert protocol.protocol_name == DEFAULT_PROTOCOL
    assert protocol.protocol_version == "1.0"


def test_name():
    """
    Deve retornar o nome do protocolo.
    """

    protocol = DiscoveryProtocol()

    assert protocol.name() == DEFAULT_PROTOCOL


def test_version():
    """
    Deve retornar a versÃ£o do protocolo.
    """

    protocol = DiscoveryProtocol()

    assert protocol.version() == "1.0"


def test_supports_broadcast():
    """
    Broadcast ainda não Ã© suportado.
    """

    protocol = DiscoveryProtocol()

    assert protocol.supports_broadcast() is False


def test_supports_multicast():
    """
    Multicast ainda não Ã© suportado.
    """

    protocol = DiscoveryProtocol()

    assert protocol.supports_multicast() is False


def test_supports_mdns():
    """
    mDNS ainda não Ã© suportado.
    """

    protocol = DiscoveryProtocol()

    assert protocol.supports_mdns() is False


def test_supports_ssdp():
    """
    SSDP ainda não Ã© suportado.
    """

    protocol = DiscoveryProtocol()

    assert protocol.supports_ssdp() is False


def test_repr():
    """
    Deve gerar representaÃ§Ã£o textual.
    """

    protocol = DiscoveryProtocol()

    representation = repr(protocol)

    assert "DiscoveryProtocol" in representation
    assert MANUFACTURER in representation
    assert DEFAULT_PROTOCOL in representation
    assert "1.0" in representation

