"""
Audio Copilot

Official Driver Plugin
Mackie

Discovery information model tests.
"""

from src.official_drivers.mackie.models.discovery_info import (
    DiscoveryInfo,
)


def test_default_values() -> None:
    """
    Deve inicializar os valores padrão corretamente.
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

    info = DiscoveryInfo(port=8080)

    assert info.discovery_port() == 8080


def test_manufacturer_name() -> None:
    """
    Deve retornar o fabricante.
    """

    info = DiscoveryInfo(manufacturer="Mackie")

    assert info.manufacturer_name() == "Mackie"


def test_family_name() -> None:
    """
    Deve retornar a família.
    """

    info = DiscoveryInfo(family="DL Series")

    assert info.family_name() == "DL Series"


def test_model_name() -> None:
    """
    Deve retornar o modelo.
    """

    info = DiscoveryInfo(model="DL32S")

    assert info.model_name() == "DL32S"


def test_repr() -> None:
    """
    Deve gerar a representação textual corretamente.
    """

    info = DiscoveryInfo(
        ip_address="192.168.1.100",
        port=8080,
        manufacturer="Mackie",
        family="DL Series",
        model="DL32S",
    )

    assert repr(info) == (
        "DiscoveryInfo("
        "ip_address='192.168.1.100', "
        "port=8080, "
        "manufacturer='Mackie', "
        "family='DL Series', "
        "model='DL32S')"
    )

