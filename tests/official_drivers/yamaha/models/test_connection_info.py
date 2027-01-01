"""
Tests for ConnectionInfo.
"""

from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)
from src.official_drivers.yamaha.models.connection_info import (
    ConnectionInfo,
)


def test_default_values():
    info = ConnectionInfo()

    assert info.manufacturer == MANUFACTURER
    assert info.ip_address == ""
    assert info.port == 0
    assert info.protocol == ""
    assert info.connected is False
    assert info.is_connected is False


def test_custom_values():
    info = ConnectionInfo(
        ip_address="192.168.0.100",
        port=49280,
        protocol="Yamaha Console Protocol",
        connected=True,
    )

    assert info.manufacturer == MANUFACTURER
    assert info.ip_address == "192.168.0.100"
    assert info.port == 49280
    assert info.protocol == "Yamaha Console Protocol"
    assert info.connected is True
    assert info.is_connected is True


def test_is_connected_property():
    disconnected = ConnectionInfo()
    connected = ConnectionInfo(connected=True)

    assert disconnected.is_connected is False
    assert connected.is_connected is True


def test_dataclass_is_frozen():
    info = ConnectionInfo()

    try:
        info.port = 1234
        assert False, "ConnectionInfo deve ser imutável."
    except AttributeError:
        pass


def test_repr():
    info = ConnectionInfo(
        ip_address="10.0.0.10",
        port=12345,
        connected=True,
    )

    expected = (
        "ConnectionInfo("
        "manufacturer='Yamaha', "
        "ip='10.0.0.10', "
        "port=12345, "
        "connected=True)"
    )

    assert repr(info) == expected

