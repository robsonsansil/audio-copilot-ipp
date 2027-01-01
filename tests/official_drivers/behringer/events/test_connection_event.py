"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Connection event.
"""

from datetime import datetime

from src.official_drivers.behringer.events.connection_event import (
    BehringerConnectionEvent,
)


def test_create_connected_event() -> None:
    """
    Deve criar um evento de conexão.
    """

    event = BehringerConnectionEvent(
        connected=True,
    )

    assert event.connected is True
    assert event.message == ""
    assert isinstance(event.timestamp, datetime)


def test_create_disconnected_event() -> None:
    """
    Deve criar um evento de desconexão.
    """

    event = BehringerConnectionEvent(
        connected=False,
        message="Connection lost.",
    )

    assert event.connected is False
    assert event.message == "Connection lost."


def test_is_connected_returns_true() -> None:
    """
    Deve indicar corretamente quando o evento representa uma
    conexão.
    """

    event = BehringerConnectionEvent(
        connected=True,
    )

    assert event.is_connected() is True
    assert event.is_disconnected() is False


def test_is_disconnected_returns_true() -> None:
    """
    Deve indicar corretamente quando o evento representa uma
    desconexão.
    """

    event = BehringerConnectionEvent(
        connected=False,
    )

    assert event.is_connected() is False
    assert event.is_disconnected() is True


def test_repr_contains_class_name() -> None:
    """
    A representação textual deve conter informações úteis.
    """

    event = BehringerConnectionEvent(
        connected=True,
    )

    representation = repr(event)

    assert "BehringerConnectionEvent" in representation
    assert "connected=True" in representation
    assert "timestamp=" in representation
