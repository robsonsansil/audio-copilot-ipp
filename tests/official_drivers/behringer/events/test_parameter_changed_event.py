"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Parameter changed event.
"""

from datetime import datetime

from src.official_drivers.behringer.events.parameter_changed_event import (
    BehringerParameterChangedEvent,
)
from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


def test_create_parameter_changed_event() -> None:
    """
    Deve criar um evento de alteração de parâmetro.
    """

    console = ConsoleInfo(
        model="X32 Rack",
        ip_address="192.168.1.100",
    )

    event = BehringerParameterChangedEvent(
        console=console,
        parameter="gain",
        old_value=0.0,
        new_value=6.0,
    )

    assert event.console == console
    assert event.parameter == "gain"
    assert event.old_value == 0.0
    assert event.new_value == 6.0
    assert isinstance(event.timestamp, datetime)


def test_has_changed_returns_true() -> None:
    """
    Deve retornar True quando o valor foi alterado.
    """

    console = ConsoleInfo()

    event = BehringerParameterChangedEvent(
        console=console,
        parameter="mute",
        old_value=False,
        new_value=True,
    )

    assert event.has_changed() is True


def test_has_changed_returns_false() -> None:
    """
    Deve retornar False quando o valor permanece igual.
    """

    console = ConsoleInfo()

    event = BehringerParameterChangedEvent(
        console=console,
        parameter="pan",
        old_value=0,
        new_value=0,
    )

    assert event.has_changed() is False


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

    event = BehringerParameterChangedEvent(
        console=console,
        parameter="fader",
        old_value=-10.0,
        new_value=-5.0,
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

    event = BehringerParameterChangedEvent(
        console=console,
        parameter="gain",
        old_value=0,
        new_value=5,
    )

    representation = repr(event)

    assert "BehringerParameterChangedEvent" in representation
    assert "parameter='gain'" in representation
    assert "old_value=0" in representation
    assert "new_value=5" in representation
    assert "timestamp=" in representation
