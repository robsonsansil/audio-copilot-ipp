"""
Tests for Connection State.
"""

from src.official_drivers.soundcraft.connection.connection_state import (
    ConnectionState,
    ConnectionStatus,
)


def test_create_connection_state() -> None:
    """
    Deve criar um ConnectionState.
    """
    state = ConnectionState()

    assert isinstance(state, ConnectionState)


def test_initial_state() -> None:
    """
    Deve iniciar desconectado.
    """
    state = ConnectionState()

    assert state.status is ConnectionStatus.DISCONNECTED
    assert state.is_disconnected is True
    assert state.is_connected is False
    assert state.is_connecting is False
    assert state.is_disconnecting is False
    assert state.is_reconnecting is False


def test_connect() -> None:
    """
    Deve alterar o estado para CONNECTED.
    """
    state = ConnectionState()

    state.connect()

    assert state.status is ConnectionStatus.CONNECTED
    assert state.is_connected is True
    assert state.is_disconnected is False


def test_disconnect() -> None:
    """
    Deve alterar o estado para DISCONNECTED.
    """
    state = ConnectionState()

    state.connect()
    state.disconnect()

    assert state.status is ConnectionStatus.DISCONNECTED
    assert state.is_disconnected is True
    assert state.is_connected is False


def test_start_connecting() -> None:
    """
    Deve alterar o estado para CONNECTING.
    """
    state = ConnectionState()

    state.start_connecting()

    assert state.status is ConnectionStatus.CONNECTING
    assert state.is_connecting is True
    assert state.is_connected is False


def test_start_disconnecting() -> None:
    """
    Deve alterar o estado para DISCONNECTING.
    """
    state = ConnectionState()

    state.start_disconnecting()

    assert state.status is ConnectionStatus.DISCONNECTING
    assert state.is_disconnecting is True
    assert state.is_connected is False


def test_reconnect() -> None:
    """
    Deve alterar o estado para RECONNECTING.
    """
    state = ConnectionState()

    state.reconnect()

    assert state.status is ConnectionStatus.RECONNECTING
    assert state.is_reconnecting is True
    assert state.is_connected is False


def test_reset() -> None:
    """
    reset() deve retornar ao estado DISCONNECTED.
    """
    state = ConnectionState()

    state.connect()
    state.reset()

    assert state.status is ConnectionStatus.DISCONNECTED
    assert state.is_disconnected is True
    assert state.is_connected is False


def test_multiple_state_transitions() -> None:
    """
    Deve permitir várias transições de estado.
    """
    state = ConnectionState()

    state.start_connecting()
    assert state.status is ConnectionStatus.CONNECTING

    state.connect()
    assert state.status is ConnectionStatus.CONNECTED

    state.reconnect()
    assert state.status is ConnectionStatus.RECONNECTING

    state.start_disconnecting()
    assert state.status is ConnectionStatus.DISCONNECTING

    state.disconnect()
    assert state.status is ConnectionStatus.DISCONNECTED


def test_repr() -> None:
    """
    __repr__ deve conter o estado atual.
    """
    state = ConnectionState()

    representation = repr(state)

    assert "ConnectionState" in representation
    assert "DISCONNECTED" in representation
