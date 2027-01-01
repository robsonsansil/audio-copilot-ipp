"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Reconnect event.
"""

from datetime import datetime

from src.official_drivers.behringer.events.reconnect_event import (
    BehringerReconnectEvent,
)
from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


def test_create_reconnect_event() -> None:
    """
    Deve criar um evento de reconexão.
    """

    console = ConsoleInfo(
        model="X32 Rack",
        ip_address="192.168.1.100",
    )

    event = BehringerReconnectEvent(
        console=console,
        attempt=1,
    )

    assert event.console == console
    assert event.attempt == 1
    assert event.success is False
    assert isinstance(event.timestamp, datetime)


def test_create_successful_reconnect_event() -> None:
    """
    Deve permitir criar um evento de reconexão bem-sucedida.
    """

    console = ConsoleInfo(
        model="Wing",
        ip_address="10.0.0.20",
    )

    event = BehringerReconnectEvent(
        console=console,
        attempt=3,
        success=True,
    )

    assert event.attempt == 3
    assert event.success is True


def test_event_keeps_console_information() -> None:
    """
    Deve manter as informações da console associada ao evento.
    """

    console = ConsoleInfo(
        manufacturer="Behringer",
        family="X32",
        model="X32 Compact",
        ip_address="192.168.0.10",
    )

    event = BehringerReconnectEvent(
        console=console,
        attempt=2,
    )

    assert event.console.manufacturer == "Behringer"
    assert event.console.family == "X32"
    assert event.console.model == "X32 Compact"
    assert event.console.ip_address == "192.168.0.10"


def test_repr_contains_event_information() -> None:
    """
    A representação textual deve conter informações úteis.
    """

    console = ConsoleInfo(
        model="X32 Producer",
        ip_address="192.168.1.25",
    )

    event = BehringerReconnectEvent(
        console=console,
        attempt=4,
        success=True,
    )

    representation = repr(event)

    assert "BehringerReconnectEvent" in representation
    assert "model='X32 Producer'" in representation
    assert "ip='192.168.1.25'" in representation
    assert "attempt=4" in representation
    assert "success=True" in representation
    assert "timestamp=" in representation
