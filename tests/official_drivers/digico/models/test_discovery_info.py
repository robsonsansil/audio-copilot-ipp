"""
Audio Copilot

Official Driver Plugin
DiGiCo

Tests for discovery information model.
"""

from src.official_drivers.digico.models.discovery_info import (
    DiscoveryInfo,
)


def test_default_values() -> None:
    """
    Deve criar o objeto com os valores padrão.
    """

    info = DiscoveryInfo()

    assert info.ip_address == ""
    assert info.port == 0
    assert info.manufacturer == ""
    assert info.family == ""
    assert info.model == ""


def test_address() -> None:
    """
    Deve retornar o endereço IP.
    """

    info = DiscoveryInfo(ip_address="192.168.1.100")

    assert info.address() == "192.168.1.100"


def test_discovery_port() -> None:
    """
    Deve retornar a porta de descoberta.
    """

    info = DiscoveryInfo(port=5000)

    assert info.discovery_port() == 5000


def test_manufacturer_name() -> None:
    """
    Deve retornar o fabricante.
    """

    info = DiscoveryInfo(manufacturer="DiGiCo")

    assert info.manufacturer_name() == "DiGiCo"


def test_family_name() -> None:
    """
    Deve retornar a família.
    """

    info = DiscoveryInfo(family="Quantum Series")

    assert info.family_name() == "Quantum Series"


def test_model_name() -> None:
    """
    Deve retornar o modelo.
    """

    info = DiscoveryInfo(model="Quantum338")

    assert info.model_name() == "Quantum338"


def test_repr() -> None:
    """
    Deve gerar uma representação textual válida.
    """

    info = DiscoveryInfo(
        ip_address="192.168.0.100",
        port=8000,
        manufacturer="DiGiCo",
        family="SD Series",
        model="SD12",
    )

    assert repr(info) == (
        "DiscoveryInfo("
        "ip_address='192.168.0.100', "
        "port=8000, "
        "manufacturer='DiGiCo', "
        "family='SD Series', "
        "model='SD12')"
    )


def test_ip_address_type() -> None:
    """
    ip_address deve ser string.
    """

    info = DiscoveryInfo()

    assert isinstance(info.ip_address, str)


def test_port_type() -> None:
    """
    port deve ser inteiro.
    """

    info = DiscoveryInfo()

    assert isinstance(info.port, int)


def test_manufacturer_type() -> None:
    """
    manufacturer deve ser string.
    """

    info = DiscoveryInfo()

    assert isinstance(info.manufacturer, str)


def test_family_type() -> None:
    """
    family deve ser string.
    """

    info = DiscoveryInfo()

    assert isinstance(info.family, str)


def test_model_type() -> None:
    """
    model deve ser string.
    """

    info = DiscoveryInfo()

    assert isinstance(info.model, str)


def test_methods_return_expected_values() -> None:
    """
    Os métodos devem retornar os mesmos valores dos atributos.
    """

    info = DiscoveryInfo(
        ip_address="10.10.10.20",
        port=9000,
        manufacturer="DiGiCo",
        family="S Series",
        model="S21",
    )

    assert info.address() == info.ip_address
    assert info.discovery_port() == info.port
    assert info.manufacturer_name() == info.manufacturer
    assert info.family_name() == info.family
    assert info.model_name() == info.model


def test_dataclass_fields_exist() -> None:
    """
    Deve possuir todos os atributos esperados.
    """

    info = DiscoveryInfo()

    assert hasattr(info, "ip_address")
    assert hasattr(info, "port")
    assert hasattr(info, "manufacturer")
    assert hasattr(info, "family")
    assert hasattr(info, "model")


def test_empty_discovery_info() -> None:
    """
    Deve aceitar valores vazios.
    """

    info = DiscoveryInfo()

    assert info.address() == ""
    assert info.discovery_port() == 0
    assert info.manufacturer_name() == ""
    assert info.family_name() == ""
    assert info.model_name() == ""


def test_custom_discovery_info() -> None:
    """
    Deve armazenar corretamente valores personalizados.
    """

    info = DiscoveryInfo(
        ip_address="172.16.1.10",
        port=10024,
        manufacturer="DiGiCo",
        family="Quantum Series",
        model="Quantum852",
    )

    assert info.address() == "172.16.1.10"
    assert info.discovery_port() == 10024
    assert info.manufacturer_name() == "DiGiCo"
    assert info.family_name() == "Quantum Series"
    assert info.model_name() == "Quantum852"

