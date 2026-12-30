"""
Audio Copilot

Official Driver Plugin
Waves

Connection information tests.
"""

from src.official_drivers.waves.models.connection_info import (
    ConnectionInfo,
)


def test_default_connection_info() -> None:
    """
    Deve criar informaÃ§Ãµes de conexÃ£o padrÃ£o.
    """

    connection = ConnectionInfo()

    assert connection.ip_address == ""
    assert connection.port == 0
    assert connection.protocol == ""


def test_address() -> None:
    """
    Deve retornar o endereÃ§o IP.
    """

    connection = ConnectionInfo(
        ip_address="192.168.0.100",
    )

    assert connection.address() == "192.168.0.100"


def test_connection_port() -> None:
    """
    Deve retornar a porta de comunicaÃ§Ã£o.
    """

    connection = ConnectionInfo(
        port=55000,
    )

    assert connection.connection_port() == 55000


def test_protocol_name() -> None:
    """
    Deve retornar o protocolo utilizado.
    """

    connection = ConnectionInfo(
        protocol="TCP",
    )

    assert connection.protocol_name() == "TCP"


def test_repr() -> None:
    """
    Deve gerar representaÃ§Ã£o textual.
    """

    connection = ConnectionInfo(
        ip_address="192.168.0.100",
        port=55000,
        protocol="TCP",
    )

    assert repr(connection) == (
        "ConnectionInfo("
        "ip_address='192.168.0.100', "
        "port=55000, "
        "protocol='TCP')"
    )
