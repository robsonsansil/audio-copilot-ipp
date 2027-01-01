"""
Tests for Official Driver Plugin
Solid State Logic

Discovery information model.
"""

from src.official_drivers.ssl.models.discovery_info import (
    DiscoveryInfo,
)


def test_default_values():
    """
    Deve criar a classe com os valores padrão.
    """

    info = DiscoveryInfo()

    assert info.ip_address == ""
    assert info.port == 0
    assert info.manufacturer == ""
    assert info.family == ""
    assert info.model == ""


def test_address():
    """
    Deve retornar o endereço IP.
    """

    info = DiscoveryInfo(ip_address="192.168.0.100")

    assert info.address() == "192.168.0.100"


def test_discovery_port():
    """
    Deve retornar a porta de descoberta.
    """

    info = DiscoveryInfo(port=10023)

    assert info.discovery_port() == 10023


def test_manufacturer_name():
    """
    Deve retornar o fabricante.
    """

    info = DiscoveryInfo(manufacturer="Solid State Logic")

    assert info.manufacturer_name() == "Solid State Logic"


def test_family_name():
    """
    Deve retornar a família.
    """

    info = DiscoveryInfo(family="Live Series")

    assert info.family_name() == "Live Series"


def test_model_name():
    """
    Deve retornar o modelo.
    """

    info = DiscoveryInfo(model="L550")

    assert info.model_name() == "L550"


def test_repr():
    """
    Deve gerar uma representação textual válida.
    """

    info = DiscoveryInfo(
        ip_address="192.168.0.100",
        port=10023,
        manufacturer="Solid State Logic",
        family="Live Series",
        model="L550",
    )

    assert repr(info) == (
        "DiscoveryInfo("
        "ip_address='192.168.0.100', "
        "port=10023, "
        "manufacturer='Solid State Logic', "
        "family='Live Series', "
        "model='L550')"
    )


def test_slots():
    """
    Deve utilizar slots.
    """

    info = DiscoveryInfo()

    assert hasattr(info, "__slots__")


def test_instance():
    """
    Deve ser possível instanciar a classe.
    """

    info = DiscoveryInfo()

    assert isinstance(info, DiscoveryInfo)

