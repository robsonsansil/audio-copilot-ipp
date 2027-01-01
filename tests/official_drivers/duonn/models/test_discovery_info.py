"""
Audio Copilot

Official Driver Plugin
Duonn

Tests for discovery information model.
"""

from src.official_drivers.duonn.models.discovery_info import (
    DiscoveryInfo,
)


def test_default_values():
    """
    Verifica os valores padrão.
    """

    discovery = DiscoveryInfo()

    assert discovery.ip_address == ""
    assert discovery.port == 0
    assert discovery.manufacturer == ""
    assert discovery.family == ""
    assert discovery.model == ""


def test_address():
    """
    Verifica o método address().
    """

    discovery = DiscoveryInfo(
        ip_address="192.168.1.100",
    )

    assert discovery.address() == "192.168.1.100"


def test_discovery_port():
    """
    Verifica o método discovery_port().
    """

    discovery = DiscoveryInfo(
        port=6000,
    )

    assert discovery.discovery_port() == 6000


def test_manufacturer_name():
    """
    Verifica o método manufacturer_name().
    """

    discovery = DiscoveryInfo(
        manufacturer="Duonn",
    )

    assert discovery.manufacturer_name() == "Duonn"


def test_family_name():
    """
    Verifica o método family_name().
    """

    discovery = DiscoveryInfo(
        family="Atrium Series",
    )

    assert discovery.family_name() == "Atrium Series"


def test_model_name():
    """
    Verifica o método model_name().
    """

    discovery = DiscoveryInfo(
        model="Atrium 32",
    )

    assert discovery.model_name() == "Atrium 32"


def test_repr():
    """
    Verifica a representação textual.
    """

    discovery = DiscoveryInfo(
        ip_address="192.168.1.100",
        port=6000,
        manufacturer="Duonn",
        family="Atrium Series",
        model="Atrium 32",
    )

    expected = (
        "DiscoveryInfo("
        "ip_address='192.168.1.100', "
        "port=6000, "
        "manufacturer='Duonn', "
        "family='Atrium Series', "
        "model='Atrium 32')"
    )

    assert repr(discovery) == expected

