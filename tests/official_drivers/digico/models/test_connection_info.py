"""
Audio Copilot

Official Driver Plugin
DiGiCo

Tests for connection information model.
"""

from src.official_drivers.digico.models.connection_info import (
    ConnectionInfo,
)


def test_default_values() -> None:
    """
    Deve criar o objeto com os valores padrão.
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

    info = ConnectionInfo(port=8000)

    assert info.connection_port() == 8000


def test_protocol_name() -> None:
    """
    Deve retornar o protocolo utilizado.
    """

    info = ConnectionInfo(protocol="TCP")

    assert info.protocol_name() == "TCP"


def test_repr() -> None:
    """
    Deve gerar uma representação textual válida.
    """

    info = ConnectionInfo(
        ip_address="10.0.0.10",
        port=9000,
        protocol="UDP",
    )

    assert repr(info) == (
        "ConnectionInfo("
        "ip_address='10.0.0.10', "
        "port=9000, "
        "protocol='UDP')"
    )


def test_ip_address_type() -> None:
    """
    ip_address deve ser string.
    """

    info = ConnectionInfo()

    assert isinstance(info.ip_address, str)


def test_port_type() -> None:
    """
    port deve ser inteiro.
    """

    info = ConnectionInfo()

    assert isinstance(info.port, int)


def test_protocol_type() -> None:
    """
    protocol deve ser string.
    """

    info = ConnectionInfo()

    assert isinstance(info.protocol, str)


def test_methods_return_expected_values() -> None:
    """
    Os métodos devem retornar os mesmos valores dos atributos.
    """

    info = ConnectionInfo(
        ip_address="192.168.0.50",
        port=10023,
        protocol="TCP",
    )

    assert info.address() == info.ip_address
    assert info.connection_port() == info.port
    assert info.protocol_name() == info.protocol


def test_dataclass_fields_exist() -> None:
    """
    Deve possuir todos os atributos esperados.
    """

    info = ConnectionInfo()

    assert hasattr(info, "ip_address")
    assert hasattr(info, "port")
    assert hasattr(info, "protocol")


def test_empty_connection_info() -> None:
    """
    Deve aceitar valores vazios.
    """

    info = ConnectionInfo()

    assert info.address() == ""
    assert info.connection_port() == 0
    assert info.protocol_name() == ""


def test_custom_connection_info() -> None:
    """
    Deve armazenar corretamente valores personalizados.
    """

    info = ConnectionInfo(
        ip_address="172.16.10.5",
        port=12345,
        protocol="DiGiCo",
    )

    assert info.address() == "172.16.10.5"
    assert info.connection_port() == 12345
    assert info.protocol_name() == "DiGiCo"


def test_address_return_type() -> None:
    """
    address() deve retornar string.
    """

    info = ConnectionInfo()

    assert isinstance(info.address(), str)


def test_connection_port_return_type() -> None:
    """
    connection_port() deve retornar inteiro.
    """

    info = ConnectionInfo()

    assert isinstance(info.connection_port(), int)


def test_protocol_name_return_type() -> None:
    """
    protocol_name() deve retornar string.
    """

    info = ConnectionInfo()

    assert isinstance(info.protocol_name(), str)

