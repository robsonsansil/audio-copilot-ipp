"""
Tests

Audio Copilot

Device Discovery Engine

ConnectionState enumeration.
"""

from src.discovery.enums.connection_state import ConnectionState


def test_connection_state_is_enum() -> None:
    """
    Garante que ConnectionState possua todos os estados esperados.
    """

    assert len(ConnectionState) == 7


def test_disconnected() -> None:
    assert ConnectionState.DISCONNECTED.value == "disconnected"


def test_connecting() -> None:
    assert ConnectionState.CONNECTING.value == "connecting"


def test_connected() -> None:
    assert ConnectionState.CONNECTED.value == "connected"


def test_reconnecting() -> None:
    assert ConnectionState.RECONNECTING.value == "reconnecting"


def test_timeout() -> None:
    assert ConnectionState.TIMEOUT.value == "timeout"


def test_failed() -> None:
    assert ConnectionState.FAILED.value == "failed"


def test_closed() -> None:
    assert ConnectionState.CLOSED.value == "closed"


def test_str_returns_value() -> None:
    """
    __str__ deve retornar o valor textual do enum.
    """

    assert str(ConnectionState.CONNECTED) == "connected"
    assert str(ConnectionState.CLOSED) == "closed"

