"""
Tests for Official Driver Plugin
Solid State Logic

Connection information model.
"""

from src.official_drivers.ssl.models.connection_info import (
    ConnectionInfo,
)


def test_default_values():
    """
    Deve criar a classe com os valores padrão.
    """

    info = ConnectionInfo()

    assert info.ip_address == ""
    assert info.port == 0
    assert info.protocol == ""


def test_address():
    """
    Deve retornar o endereço IP.
    """

    info = ConnectionInfo(ip_address="192.168.0.100")

    assert info.address() == "192.168.0.100"


def test_connection_port():
    """
    Deve retornar a porta de comunicação.
    """

    info = ConnectionInfo(port=10023)

    assert info.connection_port() == 10023


def test_protocol_name():
    """
    Deve retornar o protocolo utilizado.
    """

    info = ConnectionInfo(protocol="SSL Remote")

    assert info.protocol_name() == "SSL Remote"


def test_repr():
    """
    Deve gerar uma representação textual válida.
    """

    info = ConnectionInfo(
        ip_address="192.168.0.100",
        port=10023,
        protocol="SSL Remote",
    )

    assert repr(info) == (
        "ConnectionInfo("
        "ip_address='192.168.0.100', "
        "port=10023, "
        "protocol='SSL Remote')"
    )


def test_slots():
    """
    Deve utilizar slots.
    """

    info = ConnectionInfo()

    assert hasattr(info, "__slots__")


def test_instance():
    """
    Deve ser possível instanciar a classe.
    """

    info = ConnectionInfo()

    assert isinstance(info, ConnectionInfo)

