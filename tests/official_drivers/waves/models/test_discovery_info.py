"""
Audio Copilot

Official Driver Plugin
Waves

Discovery information tests.
"""

from src.official_drivers.waves.models.discovery_info import (
    DiscoveryInfo,
)


def test_default_discovery_info() -> None:
    """
    Deve criar informações de descoberta padrão.
    """

    discovery = DiscoveryInfo()

    assert discovery.ip_address == ""
    assert discovery.port == 0
    assert discovery.manufacturer == ""
    assert discovery.family == ""
    assert discovery.model == ""


def test_address() -> None:
    """
    Deve retornar o endereço IP.
    """

    discovery = DiscoveryInfo(
        ip_address="192.168.0.100",
    )

    assert discovery.address() == "192.168.0.100"


def test_discovery_port() -> None:
    """
    Deve retornar a porta utilizada na descoberta.
    """

    discovery = DiscoveryInfo(
        port=55000,
    )

    assert discovery.discovery_port() == 55000


def test_manufacturer_name() -> None:
    """
    Deve retornar o fabricante.
    """

    discovery = DiscoveryInfo(
        manufacturer="Waves",
    )

    assert discovery.manufacturer_name() == "Waves"


def test_family_name() -> None:
    """
    Deve retornar a família.
    """

    discovery = DiscoveryInfo(
        family="eMotion LV1",
    )

    assert discovery.family_name() == "eMotion LV1"


def test_model_name() -> None:
    """
    Deve retornar o modelo.
    """

    discovery = DiscoveryInfo(
        model="LV1",
    )

    assert discovery.model_name() == "LV1"


def test_repr() -> None:
    """
    Deve gerar representação textual.
    """

    discovery = DiscoveryInfo(
        ip_address="192.168.0.100",
        port=55000,
        manufacturer="Waves",
        family="eMotion LV1",
        model="LV1",
    )

    assert repr(discovery) == (
        "DiscoveryInfo("
        "ip_address='192.168.0.100', "
        "port=55000, "
        "manufacturer='Waves', "
        "family='eMotion LV1', "
        "model='LV1')"
    )

