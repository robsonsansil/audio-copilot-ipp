"""
Audio Copilot

Official Driver Plugin
Avid

Tests for discovery information model.
"""

from src.official_drivers.avid.models.discovery_info import (
    DiscoveryInfo,
)


def test_default_ip_address() -> None:
    """
    Deve iniciar com endereço IP vazio.
    """

    info = DiscoveryInfo()

    assert info.ip_address == ""


def test_default_port() -> None:
    """
    Deve iniciar com porta igual a zero.
    """

    info = DiscoveryInfo()

    assert info.port == 0


def test_default_manufacturer() -> None:
    """
    Deve iniciar com fabricante vazio.
    """

    info = DiscoveryInfo()

    assert info.manufacturer == ""


def test_default_family() -> None:
    """
    Deve iniciar com família vazia.
    """

    info = DiscoveryInfo()

    assert info.family == ""


def test_default_model() -> None:
    """
    Deve iniciar com modelo vazio.
    """

    info = DiscoveryInfo()

    assert info.model == ""


def test_address() -> None:
    """
    Deve retornar o endereço IP informado.
    """

    info = DiscoveryInfo(
        ip_address="192.168.1.100",
    )

    assert info.address() == "192.168.1.100"


def test_discovery_port() -> None:
    """
    Deve retornar a porta informada.
    """

    info = DiscoveryInfo(
        port=5000,
    )

    assert info.discovery_port() == 5000


def test_manufacturer_name() -> None:
    """
    Deve retornar o fabricante informado.
    """

    info = DiscoveryInfo(
        manufacturer="Avid",
    )

    assert info.manufacturer_name() == "Avid"


def test_family_name() -> None:
    """
    Deve retornar a família informada.
    """

    info = DiscoveryInfo(
        family="VENUE Series",
    )

    assert info.family_name() == "VENUE Series"


def test_model_name() -> None:
    """
    Deve retornar o modelo informado.
    """

    info = DiscoveryInfo(
        model="S6L",
    )

    assert info.model_name() == "S6L"


def test_repr() -> None:
    """
    Deve gerar a representação textual correta.
    """

    info = DiscoveryInfo(
        ip_address="192.168.1.100",
        port=5000,
        manufacturer="Avid",
        family="VENUE Series",
        model="S6L",
    )

    assert repr(info) == (
        "DiscoveryInfo("
        "ip_address='192.168.1.100', "
        "port=5000, "
        "manufacturer='Avid', "
        "family='VENUE Series', "
        "model='S6L')"
    )

