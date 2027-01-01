"""
Tests for Roland connection information model.
"""

from src.official_drivers.roland.models.connection_info import (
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
    Deve iniciar com porta igual a zero.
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

    connection = ConnectionInfo(
        ip_address="192.168.1.100",
    )

    assert connection.address() == "192.168.1.100"


def test_connection_port() -> None:
    """
    Deve retornar a porta de comunicação.
    """

    connection = ConnectionInfo(
        port=10023,
    )

    assert connection.connection_port() == 10023


def test_protocol_name() -> None:
    """
    Deve retornar o protocolo utilizado.
    """

    connection = ConnectionInfo(
        protocol="UDP",
    )

    assert connection.protocol_name() == "UDP"


def test_repr() -> None:
    """
    Deve retornar a representação textual correta.
    """

    connection = ConnectionInfo(
        ip_address="192.168.1.100",
        port=10023,
        protocol="UDP",
    )

    assert repr(connection) == (
        "ConnectionInfo("
        "ip_address='192.168.1.100', "
        "port=10023, "
        "protocol='UDP')"
    )

