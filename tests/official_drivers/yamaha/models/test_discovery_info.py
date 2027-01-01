"""
Tests for DiscoveryInfo.
"""

from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)
from src.official_drivers.yamaha.models.discovery_info import (
    DiscoveryInfo,
)


def test_default_values():
    info = DiscoveryInfo()

    assert info.manufacturer == MANUFACTURER
    assert info.hostname == ""
    assert info.ip_address == ""
    assert info.mac_address == ""
    assert info.protocol == ""
    assert info.discovered is False
    assert info.is_discovered is False


def test_custom_values():
    info = DiscoveryInfo(
        hostname="DM7-FOH",
        ip_address="192.168.0.20",
        mac_address="AA:BB:CC:DD:EE:FF",
        protocol="Yamaha Console Protocol",
        discovered=True,
    )

    assert info.manufacturer == MANUFACTURER
    assert info.hostname == "DM7-FOH"
    assert info.ip_address == "192.168.0.20"
    assert info.mac_address == "AA:BB:CC:DD:EE:FF"
    assert info.protocol == "Yamaha Console Protocol"
    assert info.discovered is True
    assert info.is_discovered is True


def test_is_discovered_property():
    not_found = DiscoveryInfo()
    found = DiscoveryInfo(discovered=True)

    assert not_found.is_discovered is False
    assert found.is_discovered is True


def test_dataclass_is_frozen():
    info = DiscoveryInfo()

    try:
        info.hostname = "Nova Console"
        assert False, "DiscoveryInfo deve ser imutável."
    except AttributeError:
        pass


def test_repr():
    info = DiscoveryInfo(
        hostname="QL5",
        ip_address="10.0.0.50",
        discovered=True,
    )

    expected = (
        "DiscoveryInfo("
        "manufacturer='Yamaha', "
        "hostname='QL5', "
        "ip='10.0.0.50', "
        "discovered=True)"
    )

    assert repr(info) == expected

