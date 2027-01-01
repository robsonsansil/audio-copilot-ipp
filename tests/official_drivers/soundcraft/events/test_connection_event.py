"""
Audio Copilot

Official Driver Plugin
Soundcraft

Tests - Connection Event.
"""

from datetime import datetime

from src.official_drivers.soundcraft.events.connection_event import (
    ConnectionEvent,
)


def test_create_connection_event():
    event = ConnectionEvent(
        address="192.168.0.100",
        port=80,
        connected=True,
    )

    assert event.address == "192.168.0.100"
    assert event.port == 80
    assert event.connected is True


def test_timestamp_is_datetime():
    event = ConnectionEvent(
        address="192.168.0.100",
        port=80,
        connected=True,
    )

    assert isinstance(event.timestamp, datetime)


def test_is_connected_true():
    event = ConnectionEvent(
        address="192.168.0.100",
        port=80,
        connected=True,
    )

    assert event.is_connected is True
    assert event.is_disconnected is False


def test_is_connected_false():
    event = ConnectionEvent(
        address="192.168.0.100",
        port=80,
        connected=False,
    )

    assert event.is_connected is False
    assert event.is_disconnected is True


def test_repr_connected():
    event = ConnectionEvent(
        address="10.0.0.5",
        port=8080,
        connected=True,
    )

    assert (
        repr(event)
        == "ConnectionEvent("
        "address='10.0.0.5', "
        "port=8080, "
        "connected=True)"
    )


def test_repr_disconnected():
    event = ConnectionEvent(
        address="127.0.0.1",
        port=8000,
        connected=False,
    )

    assert (
        repr(event)
        == "ConnectionEvent("
        "address='127.0.0.1', "
        "port=8000, "
        "connected=False)"
    )
