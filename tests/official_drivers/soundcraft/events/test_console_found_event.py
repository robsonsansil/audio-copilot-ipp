"""
Audio Copilot

Official Driver Plugin
Soundcraft

Tests - Console Found Event.
"""

from datetime import datetime

from src.official_drivers.soundcraft.events.console_found_event import (
    ConsoleFoundEvent,
)


def test_create_console_found_event():
    event = ConsoleFoundEvent(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
        address="192.168.0.100",
        port=80,
    )

    assert event.manufacturer == "Soundcraft"
    assert event.family == "Ui"
    assert event.model == "Ui24R"
    assert event.address == "192.168.0.100"
    assert event.port == 80


def test_timestamp_is_datetime():
    event = ConsoleFoundEvent(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
        address="192.168.0.100",
        port=80,
    )

    assert isinstance(event.timestamp, datetime)


def test_identifier():
    event = ConsoleFoundEvent(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
        address="192.168.0.100",
        port=80,
    )

    assert event.identifier == "Soundcraft Ui Ui24R"


def test_repr():
    event = ConsoleFoundEvent(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
        address="192.168.0.100",
        port=80,
    )

    assert (
        repr(event)
        == "ConsoleFoundEvent("
        "manufacturer='Soundcraft', "
        "family='Ui', "
        "model='Ui24R', "
        "address='192.168.0.100', "
        "port=80)"
    )
