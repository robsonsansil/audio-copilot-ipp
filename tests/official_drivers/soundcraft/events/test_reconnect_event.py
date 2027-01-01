"""
Tests for Reconnect Event.
"""

from datetime import datetime

from src.official_drivers.soundcraft.events.reconnect_event import (
    ReconnectEvent,
)


def test_should_create_reconnect_event() -> None:
    event = ReconnectEvent(
        address="192.168.0.10",
        port=80,
        attempt=1,
    )

    assert event.address == "192.168.0.10"
    assert event.port == 80
    assert event.attempt == 1
    assert isinstance(event.timestamp, datetime)


def test_identifier_should_return_address_and_port() -> None:
    event = ReconnectEvent(
        address="10.0.0.1",
        port=8080,
        attempt=3,
    )

    assert event.identifier == "10.0.0.1:8080"


def test_repr_should_contain_main_information() -> None:
    event = ReconnectEvent(
        address="127.0.0.1",
        port=5000,
        attempt=2,
    )

    representation = repr(event)

    assert "ReconnectEvent" in representation
    assert "127.0.0.1" in representation
    assert "5000" in representation
    assert "attempt=2" in representation
