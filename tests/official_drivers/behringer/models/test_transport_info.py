"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Transport information model.
"""

from src.official_drivers.behringer.models.transport_info import (
    TransportInfo,
)


def test_default_values() -> None:
    """
    Deve iniciar com os valores padrão.
    """

    transport = TransportInfo()

    assert transport.protocol == "TCP"
    assert transport.host == ""
    assert transport.port == 10023
    assert transport.timeout == 5.0
    assert transport.connected is False
    assert transport.encrypted is False
    assert transport.persistent is True
    assert transport.supports_broadcast is False
    assert transport.supports_multicast is False
    assert transport.supports_keep_alive is True


def test_custom_values() -> None:
    """
    Deve armazenar corretamente os valores informados.
    """

    transport = TransportInfo(
        protocol="UDP",
        host="192.168.1.100",
        port=10024,
        timeout=10.0,
        connected=True,
        encrypted=True,
        persistent=False,
        supports_broadcast=True,
        supports_multicast=True,
        supports_keep_alive=False,
    )

    assert transport.protocol == "UDP"
    assert transport.host == "192.168.1.100"
    assert transport.port == 10024
    assert transport.timeout == 10.0
    assert transport.connected is True
    assert transport.encrypted is True
    assert transport.persistent is False
    assert transport.supports_broadcast is True
    assert transport.supports_multicast is True
    assert transport.supports_keep_alive is False


def test_endpoint() -> None:
    """
    Deve retornar corretamente o endpoint.
    """

    transport = TransportInfo(
        host="10.0.0.20",
        port=10023,
    )

    assert transport.endpoint() == "10.0.0.20:10023"


def test_is_connected_returns_true() -> None:
    """
    Deve retornar True quando conectado.
    """

    transport = TransportInfo(
        connected=True,
    )

    assert transport.is_connected() is True


def test_is_connected_returns_false() -> None:
    """
    Deve retornar False quando desconectado.
    """

    transport = TransportInfo(
        connected=False,
    )

    assert transport.is_connected() is False


def test_uses_encryption_returns_true() -> None:
    """
    Deve retornar True quando o transporte utiliza
    criptografia.
    """

    transport = TransportInfo(
        encrypted=True,
    )

    assert transport.uses_encryption() is True


def test_uses_encryption_returns_false() -> None:
    """
    Deve retornar False quando o transporte não utiliza
    criptografia.
    """

    transport = TransportInfo(
        encrypted=False,
    )

    assert transport.uses_encryption() is False


def test_repr_contains_main_information() -> None:
    """
    Deve gerar uma representação textual útil.
    """

    transport = TransportInfo(
        protocol="TCP",
        host="192.168.0.50",
        port=10023,
        connected=True,
    )

    representation = repr(transport)

    assert "TransportInfo" in representation
    assert "protocol='TCP'" in representation
    assert "endpoint='192.168.0.50:10023'" in representation
    assert "connected=True" in representation
