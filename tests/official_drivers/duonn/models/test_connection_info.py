"""
Audio Copilot

Official Driver Plugin
Duonn

Tests for connection information model.
"""

from src.official_drivers.duonn.models.connection_info import (
    ConnectionInfo,
)


def test_default_values():
    """
    Verifica os valores padrão.
    """

    connection = ConnectionInfo()

    assert connection.ip_address == ""
    assert connection.port == 0
    assert connection.protocol == ""


def test_address():
    """
    Verifica o método address().
    """

    connection = ConnectionInfo(
        ip_address="192.168.1.100",
    )

    assert connection.address() == "192.168.1.100"


def test_connection_port():
    """
    Verifica o método connection_port().
    """

    connection = ConnectionInfo(
        port=6000,
    )

    assert connection.connection_port() == 6000


def test_protocol_name():
    """
    Verifica o método protocol_name().
    """

    connection = ConnectionInfo(
        protocol="TCP",
    )

    assert connection.protocol_name() == "TCP"


def test_repr():
    """
    Verifica a representação textual.
    """

    connection = ConnectionInfo(
        ip_address="192.168.1.100",
        port=6000,
        protocol="TCP",
    )

    expected = (
        "ConnectionInfo("
        "ip_address='192.168.1.100', "
        "port=6000, "
        "protocol='TCP')"
    )

    assert repr(connection) == expected

