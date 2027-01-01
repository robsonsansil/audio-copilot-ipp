"""
Audio Copilot

Official Driver Plugin
Mackie

Connection information model tests.
"""

from src.official_drivers.mackie.models.connection_info import (
    ConnectionInfo,
)


def test_default_values() -> None:
    """
    Deve inicializar os valores padrão corretamente.
    """

    info = ConnectionInfo()

    assert info.ip_address == ""
    assert info.port == 0
    assert info.protocol == ""


def test_address() -> None:
    """
    Deve retornar o endereço IP.
    """

    info = ConnectionInfo(ip_address="192.168.1.100")

    assert info.address() == "192.168.1.100"


def test_connection_port() -> None:
    """
    Deve retornar a porta de comunicação.
    """

    info = ConnectionInfo(port=8080)

    assert info.connection_port() == 8080


def test_protocol_name() -> None:
    """
    Deve retornar o protocolo utilizado.
    """

    info = ConnectionInfo(protocol="TCP")

    assert info.protocol_name() == "TCP"


def test_repr() -> None:
    """
    Deve gerar a representação textual corretamente.
    """

    info = ConnectionInfo(
        ip_address="192.168.1.100",
        port=8080,
        protocol="TCP",
    )

    assert repr(info) == (
        "ConnectionInfo("
        "ip_address='192.168.1.100', "
        "port=8080, "
        "protocol='TCP')"
    )

