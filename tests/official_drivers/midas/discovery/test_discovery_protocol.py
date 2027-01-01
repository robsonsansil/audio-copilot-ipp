"""
Tests for MidasDiscoveryProtocol.

Audio Copilot

Official Driver Plugin
Midas
"""

from src.official_drivers.midas.discovery.discovery_protocol import (
    MidasDiscoveryProtocol,
)


def test_default_values() -> None:
    """
    Deve criar um protocolo com os valores padrão.
    """

    protocol = MidasDiscoveryProtocol()

    assert protocol.name == "MIDAS Discovery"
    assert protocol.transport == "UDP"
    assert protocol.port == 10024
    assert protocol.broadcast_address == "255.255.255.255"
    assert protocol.multicast is False
    assert protocol.enabled is True


def test_custom_values() -> None:
    """
    Deve armazenar corretamente os valores informados.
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


def test_endpoint_returns_address_and_port() -> None:
    """
    endpoint() deve retornar o endpoint correto.
    """

    protocol = MidasDiscoveryProtocol(
        broadcast_address="10.0.0.255",
        port=12345,
    )

    assert protocol.endpoint() == "10.0.0.255:12345"


def test_is_enabled_returns_true() -> None:
    """
    is_enabled() deve retornar True quando habilitado.
    """

    protocol = MidasDiscoveryProtocol(
        enabled=True,
    )

    assert protocol.is_enabled() is True


def test_is_enabled_returns_false() -> None:
    """
    is_enabled() deve retornar False quando desabilitado.
    """

    protocol = MidasDiscoveryProtocol(
        enabled=False,
    )

    assert protocol.is_enabled() is False


def test_uses_multicast_returns_true() -> None:
    """
    uses_multicast() deve retornar True quando multicast
    estiver habilitado.
    """

    protocol = MidasDiscoveryProtocol(
        multicast=True,
    )

    assert protocol.uses_multicast() is True


def test_uses_multicast_returns_false() -> None:
    """
    uses_multicast() deve retornar False quando multicast
    estiver desabilitado.
    """

    protocol = MidasDiscoveryProtocol()

    assert protocol.uses_multicast() is False


def test_repr_contains_main_information() -> None:
    """
    __repr__ deve conter as principais informações.
    """

    protocol = MidasDiscoveryProtocol()

    representation = repr(protocol)

    assert "MidasDiscoveryProtocol" in representation
    assert "MIDAS Discovery" in representation
    assert "UDP" in representation
    assert "10024" in representation
    assert "enabled=True" in representation
