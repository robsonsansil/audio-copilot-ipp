"""
Audio Copilot

Official Driver Plugin
PreSonus

Connection information model tests.
"""

from src.official_drivers.presonus.models.connection_info import (
    ConnectionInfo,
)


def test_default_ip_address() -> None:
    """
    Deve iniciar com endereço IP vazio.
    """

    connection = ConnectionInfo()

    assert connection.ip_address == ""


def test_default_port() -> None:
    """
    Deve iniciar com porta zero.
    """

    connection = ConnectionInfo()

    assert connection.port == 0


def test_default_protocol() -> None:
    """
    Deve iniciar com protocolo vazio.
    """

    connection = ConnectionInfo()

    assert connection.protocol == ""


def test_address() -> None:
    """
    Deve retornar o endereço IP.
    """

    connection = ConnectionInfo(ip_address="192.168.1.100")

    assert connection.address() == "192.168.1.100"


def test_connection_port() -> None:
    """
    Deve retornar a porta de comunicação.
    """

    connection = ConnectionInfo(port=53000)

    assert connection.connection_port() == 53000


def test_protocol_name() -> None:
    """
    Deve retornar o protocolo utilizado.
    """

    connection = ConnectionInfo(protocol="TCP")

    assert connection.protocol_name() == "TCP"


def test_repr() -> None:
    """
    Deve gerar representação textual da classe.
    """

    connection = ConnectionInfo()

    assert repr(connection) == (
        "ConnectionInfo("
        "ip_address='', "
        "port=0, "
        "protocol='')"
    )

