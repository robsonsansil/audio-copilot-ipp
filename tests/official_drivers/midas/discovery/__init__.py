"""
Tests for the Midas discovery protocol.
"""

from src.official_drivers.midas.discovery.discovery_protocol import (
    MidasDiscoveryProtocol,
)


def test_default_values() -> None:
    """
    Deve inicializar com os valores padrão.
    """

    protocol = MidasDiscoveryProtocol()

    assert protocol.name == "MIDAS Discovery"
    assert protocol.transport == "UDP"
    assert protocol.port == 10024
    assert protocol.broadcast_address == "255.255.255.255"
    assert protocol.multicast is False
    assert protocol.enabled is True


def test_endpoint() -> None:
    """
    Deve retornar o endpoint padrão.
    """

    protocol = MidasDiscoveryProtocol()

    assert protocol.endpoint() == "255.255.255.255:10024"


def test_is_enabled() -> None:
    """
    Deve informar que o protocolo está habilitado.
    """

    protocol = MidasDiscoveryProtocol()

    assert protocol.is_enabled() is True


def test_uses_multicast() -> None:
    """
    Deve informar se utiliza multicast.
    """

    protocol = MidasDiscoveryProtocol()

    assert protocol.uses_multicast() is False


def test_custom_values() -> None:
    """
    Deve aceitar valores personalizados.
    """

    protocol = MidasDiscoveryProtocol(
        name="Custom Discovery",
        transport="TCP",
        port=5000,
        broadcast_address="192.168.1.255",
        multicast=True,
        enabled=False,
    )

    assert protocol.name == "Custom Discovery"
    assert protocol.transport == "TCP"
    assert protocol.port == 5000
    assert protocol.broadcast_address == "192.168.1.255"
    assert protocol.multicast is True
    assert protocol.enabled is False
    assert protocol.endpoint() == "192.168.1.255:5000"
    assert protocol.is_enabled() is False
    assert protocol.uses_multicast() is True


def test_repr() -> None:
    """
    Deve gerar representação textual.
    """

    protocol = MidasDiscoveryProtocol()

    text = repr(protocol)

    assert "MidasDiscoveryProtocol" in text
    assert "MIDAS Discovery" in text
    assert "UDP" in text
    assert "10024" in text
    assert "enabled=True" in text
