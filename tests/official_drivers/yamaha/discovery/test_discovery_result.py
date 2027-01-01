"""
Tests for Yamaha DiscoveryResult.
"""

from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)
from src.official_drivers.yamaha.discovery.discovery_result import (
    DiscoveryResult,
)


def test_default_values():
    """
    Deve criar um resultado vazio.
    """

    result = DiscoveryResult()

    assert result.manufacturer == MANUFACTURER
    assert result.model == ""
    assert result.ip_address == ""
    assert result.mac_address == ""
    assert result.hostname == ""
    assert result.firmware_version == ""


def test_discovered_false():
    """
    Sem endereÃ§o IP não existe console descoberta.
    """

    result = DiscoveryResult()

    assert result.discovered is False


def test_discovered_true():
    """
    Com endereÃ§o IP a console Ã© considerada descoberta.
    """

    result = DiscoveryResult(
        model="DM7",
        ip_address="192.168.0.100",
    )

    assert result.discovered is True


def test_custom_values():
    """
    Deve armazenar corretamente os dados informados.
    """

    result = DiscoveryResult(
        model="QL5",
        ip_address="192.168.1.50",
        mac_address="00:11:22:33:44:55",
        hostname="yamaha-ql5",
        firmware_version="5.80",
    )

    assert result.model == "QL5"
    assert result.ip_address == "192.168.1.50"
    assert result.mac_address == "00:11:22:33:44:55"
    assert result.hostname == "yamaha-ql5"
    assert result.firmware_version == "5.80"


def test_repr():
    """
    Deve gerar representaÃ§Ã£o textual.
    """

    result = DiscoveryResult(
        model="DM3",
        ip_address="10.0.0.10",
    )

    representation = repr(result)

    assert "DiscoveryResult" in representation
    assert MANUFACTURER in representation
    assert "DM3" in representation
    assert "10.0.0.10" in representation

