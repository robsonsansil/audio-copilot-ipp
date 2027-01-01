"""
Audio Copilot

Official Driver Plugin
Soundcraft

Tests - Heartbeat Timeout Event.
"""

from datetime import datetime

from src.official_drivers.soundcraft.events.heartbeat_timeout_event import (
    HeartbeatTimeoutEvent,
)


def test_create_heartbeat_timeout_event():
    event = HeartbeatTimeoutEvent(
        address="192.168.0.100",
        port=80,
        timeout=5.0,
    )

    assert event.address == "192.168.0.100"
    assert event.port == 80
    assert event.timeout == 5.0


def test_timestamp_is_datetime():
    event = HeartbeatTimeoutEvent(
        address="192.168.0.100",
        port=80,
        timeout=5.0,
    )

    assert isinstance(event.timestamp, datetime)


def test_identifier():
    event = HeartbeatTimeoutEvent(
        address="10.0.0.5",
        port=8080,
        timeout=3.5,
    )

    assert event.identifier == "10.0.0.5:8080"


def test_repr():
    event = HeartbeatTimeoutEvent(
        address="127.0.0.1",
        port=8000,
        timeout=10.0,
    )

    assert (
        repr(event)
        == "HeartbeatTimeoutEvent("
        "address='127.0.0.1', "
        "port=8000, "
        "timeout=10.0)"
    )
