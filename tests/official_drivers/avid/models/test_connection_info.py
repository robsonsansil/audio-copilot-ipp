"""
Audio Copilot

Official Driver Plugin
Avid

Tests for connection information model.
"""

from src.official_drivers.avid.models.connection_info import (
    ConnectionInfo,
)


def test_default_ip_address() -> None:
    """
    Deve iniciar com endereço IP vazio.
    """

    info = ConnectionInfo()

    assert info.ip_address == ""


def test_default_port() -> None:
    """
    Deve iniciar com porta igual a zero.
    """

    info = ConnectionInfo()

    assert info.port == 0


def test_default_protocol() -> None:
    """
    Deve iniciar com protocolo vazio.
    """

    info = ConnectionInfo()

    assert info.protocol == ""


def test_address() -> None:
    """
    Deve retornar o endereço IP informado.
    """

    info = ConnectionInfo(
        ip_address="192.168.0.100",
    )

    assert info.address() == "192.168.0.100"


def test_connection_port() -> None:
    """
    Deve retornar a porta informada.
    """

    info = ConnectionInfo(
        port=5000,
    )

    assert info.connection_port() == 5000


def test_protocol_name() -> None:
    """
    Deve retornar o protocolo informado.
    """

    info = ConnectionInfo(
        protocol="TCP",
    )

    assert info.protocol_name() == "TCP"


def test_repr() -> None:
    """
    Deve gerar a representação textual correta.
    """

    info = ConnectionInfo(
        ip_address="192.168.0.100",
        port=5000,
        protocol="TCP",
    )

    assert repr(info) == (
        "ConnectionInfo("
        "ip_address='192.168.0.100', "
        "port=5000, "
        "protocol='TCP')"
    )

