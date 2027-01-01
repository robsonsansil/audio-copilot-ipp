"""
Audio Copilot

Official Driver Plugin
PreSonus

Discovery information model tests.
"""

from src.official_drivers.presonus.models.discovery_info import (
    DiscoveryInfo,
)


def test_default_ip_address() -> None:
    """
    Deve iniciar com endereço IP vazio.
    """

    discovery = DiscoveryInfo()

    assert discovery.ip_address == ""


def test_default_port() -> None:
    """
    Deve iniciar com porta zero.
    """

    discovery = DiscoveryInfo()

    assert discovery.port == 0


def test_default_manufacturer() -> None:
    """
    Deve iniciar com fabricante vazio.
    """

    discovery = DiscoveryInfo()

    assert discovery.manufacturer == ""


def test_default_family() -> None:
    """
    Deve iniciar com família vazia.
    """

    discovery = DiscoveryInfo()

    assert discovery.family == ""


def test_default_model() -> None:
    """
    Deve iniciar com modelo vazio.
    """

    discovery = DiscoveryInfo()

    assert discovery.model == ""


def test_address() -> None:
    """
    Deve retornar o endereço IP.
    """

    discovery = DiscoveryInfo(ip_address="192.168.1.100")

    assert discovery.address() == "192.168.1.100"


def test_discovery_port() -> None:
    """
    Deve retornar a porta utilizada na descoberta.
    """

    discovery = DiscoveryInfo(port=53000)

    assert discovery.discovery_port() == 53000


def test_manufacturer_name() -> None:
    """
    Deve retornar o fabricante.
    """

    discovery = DiscoveryInfo(manufacturer="PreSonus")

    assert discovery.manufacturer_name() == "PreSonus"


def test_family_name() -> None:
    """
    Deve retornar a família.
    """

    discovery = DiscoveryInfo(family="StudioLive Series")

    assert discovery.family_name() == "StudioLive Series"


def test_model_name() -> None:
    """
    Deve retornar o modelo.
    """

    discovery = DiscoveryInfo(model="Series III")

    assert discovery.model_name() == "Series III"


def test_repr() -> None:
    """
    Deve gerar representação textual da classe.
    """

    discovery = DiscoveryInfo()

    assert repr(discovery) == (
        "DiscoveryInfo("
        "ip_address='', "
        "port=0, "
        "manufacturer='', "
        "family='', "
        "model='')"
    )

