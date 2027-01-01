"""
Tests for Behringer connection state.
"""

from src.official_drivers.behringer.connection.connection_state import (
    BehringerConnectionState,
)


def test_default_state():
    """Valida o estado inicial."""

    state = BehringerConnectionState()

    assert state.connected is False
    assert state.authenticated is False
    assert state.reconnecting is False
    assert state.last_error is None


def test_connect():
    """Valida conexão."""

    state = BehringerConnectionState()

    state.connect()

    assert state.connected is True
    assert state.reconnecting is False
    assert state.last_error is None


def test_authenticate():
    """Valida autenticação."""

    state = BehringerConnectionState()

    state.connect()
    state.authenticate()

    assert state.authenticated is True


def test_authenticate_without_connection():
    """Não deve autenticar sem conexão."""

    state = BehringerConnectionState()

    state.authenticate()

    assert state.authenticated is False


def test_disconnect():
    """Valida desconexão."""

    state = BehringerConnectionState()

    state.connect()
    state.authenticate()
    state.disconnect("timeout")

    assert state.connected is False
    assert state.authenticated is False
    assert state.reconnecting is False
    assert state.last_error == "timeout"


def test_start_reconnect():
    """Valida início da reconexão."""

    state = BehringerConnectionState()

    state.connect()
    state.authenticate()
    state.start_reconnect()

    assert state.connected is False
    assert state.authenticated is False
    assert state.reconnecting is True


def test_finish_reconnect():
    """Valida término da reconexão."""

    state = BehringerConnectionState()

    state.start_reconnect()
    state.finish_reconnect()

    assert state.connected is True
    assert state.reconnecting is False
    assert state.last_error is None


def test_reset():
    """Valida reset do estado."""

    state = BehringerConnectionState()

    state.connect()
    state.authenticate()
    state.disconnect("network")
    state.reset()

    assert state.connected is False
    assert state.authenticated is False
    assert state.reconnecting is False
    assert state.last_error is None
