"""
Audio Copilot

Official Driver Plugin
Soundcraft

Tests - Console Lost Event.
"""

from datetime import datetime

from src.official_drivers.soundcraft.events.console_lost_event import (
    ConsoleLostEvent,
)


def test_create_console_lost_event():
    event = ConsoleLostEvent(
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
    event = ConsoleLostEvent(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
        address="192.168.0.100",
        port=80,
    )

    assert isinstance(event.timestamp, datetime)


def test_identifier():
    event = ConsoleLostEvent(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
        address="192.168.0.100",
        port=80,
    )

    assert event.identifier == "Soundcraft Ui Ui24R"


def test_repr():
    event = ConsoleLostEvent(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
        address="192.168.0.100",
        port=80,
    )

    assert (
        repr(event)
        == "ConsoleLostEvent("
        "manufacturer='Soundcraft', "
        "family='Ui', "
        "model='Ui24R', "
        "address='192.168.0.100', "
        "port=80)"
    )
