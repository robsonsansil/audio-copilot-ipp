"""
Tests for Roland discovery information model.
"""

from src.official_drivers.roland.models.discovery_info import (
    DiscoveryInfo,
)


def test_default_values() -> None:
    """
    Deve criar a estrutura com valores padrão.
    """

    info = DiscoveryInfo()

    assert info.ip_address == ""
    assert info.port == 0
    assert info.manufacturer == ""
    assert info.family == ""
    assert info.model == ""


def test_constructor_values() -> None:
    """
    Deve armazenar corretamente os valores informados.
    """

    info = DiscoveryInfo(
        ip_address="192.168.1.100",
        port=10023,
        manufacturer="Roland",
        family="V-Mixing Series",
        model="M-480",
    )

    assert info.ip_address == "192.168.1.100"
    assert info.port == 10023
    assert info.manufacturer == "Roland"
    assert info.family == "V-Mixing Series"
    assert info.model == "M-480"


def test_address() -> None:
    """
    Deve retornar o endereço IP.
    """

    info = DiscoveryInfo(ip_address="10.0.0.20")

    assert info.address() == "10.0.0.20"


def test_discovery_port() -> None:
    """
    Deve retornar a porta utilizada na descoberta.
    """

    info = DiscoveryInfo(port=10023)

    assert info.discovery_port() == 10023


def test_manufacturer_name() -> None:
    """
    Deve retornar o fabricante.
    """

    info = DiscoveryInfo(manufacturer="Roland")

    assert info.manufacturer_name() == "Roland"


def test_family_name() -> None:
    """
    Deve retornar a família.
    """

    info = DiscoveryInfo(family="V-Mixing Series")

    assert info.family_name() == "V-Mixing Series"


def test_model_name() -> None:
    """
    Deve retornar o modelo.
    """

    info = DiscoveryInfo(model="M-300")

    assert info.model_name() == "M-300"


def test_repr() -> None:
    """
    Deve retornar a representação textual da classe.
    """

    info = DiscoveryInfo(
        ip_address="192.168.1.100",
        port=10023,
        manufacturer="Roland",
        family="V-Mixing Series",
        model="M-480",
    )

    assert repr(info) == (
        "DiscoveryInfo("
        "ip_address='192.168.1.100', "
        "port=10023, "
        "manufacturer='Roland', "
        "family='V-Mixing Series', "
        "model='M-480')"
    )

