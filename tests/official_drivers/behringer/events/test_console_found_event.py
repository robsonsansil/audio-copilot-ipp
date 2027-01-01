"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Console found event.
"""

from datetime import datetime

from src.official_drivers.behringer.events.console_found_event import (
    BehringerConsoleFoundEvent,
)
from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


def test_create_console_found_event() -> None:
    """
    Deve criar um evento de console encontrada.
    """

    console = ConsoleInfo(
        model="X32 Rack",
        ip_address="192.168.1.100",
        online=True,
    )

    event = BehringerConsoleFoundEvent(
        console=console,
    )

    assert event.console == console
    assert isinstance(event.timestamp, datetime)


def test_event_keeps_console_information() -> None:
    """
    Deve manter as informações da console associada ao evento.
    """

    console = ConsoleInfo(
        manufacturer="Behringer",
        family="X32",
        model="X32 Compact",
        ip_address="10.0.0.50",
        online=True,
    )

    event = BehringerConsoleFoundEvent(
        console=console,
    )

    assert event.console.manufacturer == "Behringer"
    assert event.console.family == "X32"
    assert event.console.model == "X32 Compact"
    assert event.console.ip_address == "10.0.0.50"


def test_repr_contains_console_information() -> None:
    """
    A representação textual deve conter informações úteis da
    console.
    """

    console = ConsoleInfo(
        model="Wing",
        ip_address="192.168.0.10",
    )

    event = BehringerConsoleFoundEvent(
        console=console,
    )

    representation = repr(event)

    assert "BehringerConsoleFoundEvent" in representation
    assert "model='Wing'" in representation
    assert "ip='192.168.0.10'" in representation
    assert "timestamp=" in representation
