"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Heartbeat timeout event.
"""

from datetime import datetime

from src.official_drivers.behringer.events.heartbeat_timeout_event import (
    BehringerHeartbeatTimeoutEvent,
)
from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


def test_create_heartbeat_timeout_event() -> None:
    """
    Deve criar um evento de timeout de heartbeat.
    """

    console = ConsoleInfo(
        model="X32 Rack",
        ip_address="192.168.1.100",
    )

    event = BehringerHeartbeatTimeoutEvent(
        console=console,
        timeout_seconds=10.0,
    )

    assert event.console == console
    assert event.timeout_seconds == 10.0
    assert isinstance(event.timestamp, datetime)


def test_event_keeps_console_information() -> None:
    """
    Deve manter as informações da console associada ao evento.
    """

    console = ConsoleInfo(
        manufacturer="Behringer",
        family="X32",
        model="Wing",
        ip_address="10.0.0.20",
    )

    event = BehringerHeartbeatTimeoutEvent(
        console=console,
        timeout_seconds=5.0,
    )

    assert event.console.manufacturer == "Behringer"
    assert event.console.family == "X32"
    assert event.console.model == "Wing"
    assert event.console.ip_address == "10.0.0.20"


def test_repr_contains_event_information() -> None:
    """
    A representação textual deve conter informações úteis.
    """

    console = ConsoleInfo(
        model="X32 Compact",
        ip_address="192.168.0.15",
    )

    event = BehringerHeartbeatTimeoutEvent(
        console=console,
        timeout_seconds=7.5,
    )

    representation = repr(event)

    assert "BehringerHeartbeatTimeoutEvent" in representation
    assert "model='X32 Compact'" in representation
    assert "ip='192.168.0.15'" in representation
    assert "timeout=7.5" in representation
    assert "timestamp=" in representation
