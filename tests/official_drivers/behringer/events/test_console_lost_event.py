"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Console lost event.
"""

from datetime import datetime

from src.official_drivers.behringer.events.console_lost_event import (
    BehringerConsoleLostEvent,
)
from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


def test_create_console_lost_event() -> None:
    """
    Deve criar um evento de console perdida.
    """

    console = ConsoleInfo(
        model="X32 Rack",
        ip_address="192.168.1.100",
        online=False,
    )

    event = BehringerConsoleLostEvent(
        console=console,
    )

    assert event.console == console
    assert event.reason == ""
    assert isinstance(event.timestamp, datetime)


def test_create_console_lost_event_with_reason() -> None:
    """
    Deve permitir informar o motivo da perda da console.
    """

    console = ConsoleInfo(
        model="X32 Compact",
        ip_address="10.0.0.50",
    )

    event = BehringerConsoleLostEvent(
        console=console,
        reason="Heartbeat timeout.",
    )

    assert event.console.model == "X32 Compact"
    assert event.reason == "Heartbeat timeout."


def test_event_keeps_console_information() -> None:
    """
    Deve manter as informações da console associada ao evento.
    """

    console = ConsoleInfo(
        manufacturer="Behringer",
        family="X32",
        model="Wing",
        ip_address="192.168.0.10",
        online=False,
    )

    event = BehringerConsoleLostEvent(
        console=console,
    )

    assert event.console.manufacturer == "Behringer"
    assert event.console.family == "X32"
    assert event.console.model == "Wing"
    assert event.console.ip_address == "192.168.0.10"


def test_repr_contains_console_information() -> None:
    """
    A representação textual deve conter informações úteis da
    console.
    """

    console = ConsoleInfo(
        model="X32 Producer",
        ip_address="192.168.1.20",
    )

    event = BehringerConsoleLostEvent(
        console=console,
    )

    representation = repr(event)

    assert "BehringerConsoleLostEvent" in representation
    assert "model='X32 Producer'" in representation
    assert "ip='192.168.1.20'" in representation
    assert "timestamp=" in representation
