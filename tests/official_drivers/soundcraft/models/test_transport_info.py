"""
Tests for TransportInfo.
"""

from src.official_drivers.soundcraft.models.transport_info import (
    TransportInfo,
)


def test_create_transport_info():
    transport = TransportInfo(
        name="TCP",
        protocol="TCP",
        port=80,
    )

    assert transport.name == "TCP"
    assert transport.protocol == "TCP"
    assert transport.port == 80
    assert transport.connected is False


def test_is_connected():
    transport = TransportInfo(
        name="TCP",
        protocol="TCP",
        port=80,
    )

    assert transport.is_connected is False

    transport.connect()

    assert transport.is_connected is True


def test_endpoint():
    transport = TransportInfo(
        name="TCP",
        protocol="TCP",
        port=1234,
    )

    assert transport.endpoint == "TCP:1234"


def test_connect():
    transport = TransportInfo(
        name="TCP",
        protocol="TCP",
        port=80,
    )

    transport.connect()

    assert transport.connected is True


def test_disconnect():
    transport = TransportInfo(
        name="TCP",
        protocol="TCP",
        port=80,
        connected=True,
    )

    transport.disconnect()

    assert transport.connected is False


def test_reset():
    transport = TransportInfo(
        name="TCP",
        protocol="TCP",
        port=80,
        connected=True,
    )

    transport.reset()

    assert transport.connected is False


def test_repr():
    transport = TransportInfo(
        name="TCP",
        protocol="TCP",
        port=80,
    )

    representation = repr(transport)

    assert "TransportInfo" in representation
    assert "TCP" in representation
    assert "80" in representation
