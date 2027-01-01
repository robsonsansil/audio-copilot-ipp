"""
Tests for Connection Info.
"""

from src.official_drivers.soundcraft.models.connection_info import (
    ConnectionInfo,
)


def test_should_create_connection_info() -> None:
    info = ConnectionInfo(
        address="192.168.1.100",
        port=80,
    )

    assert info.address == "192.168.1.100"
    assert info.port == 80
    assert info.connected is False
    assert info.protocol == "TCP"


def test_should_return_endpoint() -> None:
    info = ConnectionInfo(
        address="192.168.1.100",
        port=80,
    )

    assert info.endpoint == "192.168.1.100:80"


def test_should_detect_connected_state() -> None:
    info = ConnectionInfo(
        address="192.168.1.100",
        port=80,
        connected=True,
    )

    assert info.is_connected is True
    assert info.is_disconnected is False


def test_should_detect_disconnected_state() -> None:
    info = ConnectionInfo(
        address="192.168.1.100",
        port=80,
    )

    assert info.is_connected is False
    assert info.is_disconnected is True


def test_should_connect() -> None:
    info = ConnectionInfo(
        address="192.168.1.100",
        port=80,
    )

    info.connect()

    assert info.connected is True
    assert info.is_connected is True


def test_should_disconnect() -> None:
    info = ConnectionInfo(
        address="192.168.1.100",
        port=80,
        connected=True,
    )

    info.disconnect()

    assert info.connected is False
    assert info.is_disconnected is True


def test_should_reset_connection() -> None:
    info = ConnectionInfo(
        address="192.168.1.100",
        port=80,
        connected=True,
    )

    info.reset()

    assert info.connected is False
    assert info.is_disconnected is True


def test_should_return_repr() -> None:
    info = ConnectionInfo(
        address="192.168.1.100",
        port=80,
        connected=True,
        protocol="TCP",
    )

    expected = (
        "ConnectionInfo("
        "address='192.168.1.100', "
        "port=80, "
        "connected=True, "
        "protocol='TCP')"
    )

    assert repr(info) == expected
