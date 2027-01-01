"""
Audio Copilot

Official Driver Plugin
Midas

Tests for transport information model.
"""

from src.official_drivers.midas.models.transport_info import (
    TransportInfo,
)


def create_transport() -> TransportInfo:
    """
    Cria uma instância válida para os testes.
    """

    return TransportInfo(
        protocol="TCP",
        host="192.168.0.10",
        port=10023,
        timeout=5.0,
        connected=True,
        encrypted=True,
        persistent=True,
        supports_broadcast=False,
        supports_multicast=False,
        supports_keep_alive=True,
    )


def test_default_values() -> None:
    """
    Deve criar o modelo com os valores padrão.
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


def test_endpoint() -> None:
    """
    Deve retornar o endpoint do transporte.
    """

    transport = create_transport()

    assert transport.endpoint() == "192.168.0.10:10023"


def test_is_connected() -> None:
    """
    Deve indicar quando o transporte está conectado.
    """

    transport = create_transport()

    assert transport.is_connected() is True


def test_is_not_connected() -> None:
    """
    Deve indicar quando o transporte não está conectado.
    """

    transport = TransportInfo()

    assert transport.is_connected() is False


def test_uses_encryption() -> None:
    """
    Deve indicar quando o transporte utiliza criptografia.
    """

    transport = create_transport()

    assert transport.uses_encryption() is True


def test_without_encryption() -> None:
    """
    Deve indicar quando o transporte não utiliza criptografia.
    """

    transport = TransportInfo()

    assert transport.uses_encryption() is False


def test_repr() -> None:
    """
    Deve gerar a representação textual do modelo.
    """

    transport = create_transport()

    representation = repr(transport)

    assert "TransportInfo" in representation
    assert "TCP" in representation
    assert "192.168.0.10:10023" in representation
    assert "connected=True" in representation
