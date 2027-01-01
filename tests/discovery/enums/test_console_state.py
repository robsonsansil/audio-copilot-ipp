"""
Tests

Audio Copilot

Device Discovery Engine

ConsoleState enumeration.
"""

from src.discovery.enums.console_state import ConsoleState


def test_console_state_is_enum() -> None:
    """
    Garante que ConsoleState possua todos os estados esperados.
    """

    assert len(ConsoleState) == 8


def test_discovered() -> None:
    assert ConsoleState.DISCOVERED.value == "discovered"


def test_identified() -> None:
    assert ConsoleState.IDENTIFIED.value == "identified"


def test_available() -> None:
    assert ConsoleState.AVAILABLE.value == "available"


def test_connecting() -> None:
    assert ConsoleState.CONNECTING.value == "connecting"


def test_connected() -> None:
    assert ConsoleState.CONNECTED.value == "connected"


def test_disconnected() -> None:
    assert ConsoleState.DISCONNECTED.value == "disconnected"


def test_unavailable() -> None:
    assert ConsoleState.UNAVAILABLE.value == "unavailable"


def test_lost() -> None:
    assert ConsoleState.LOST.value == "lost"


def test_str_returns_value() -> None:
    """
    __str__ deve retornar o valor textual do enum.
    """

    assert str(ConsoleState.CONNECTED) == "connected"
    assert str(ConsoleState.LOST) == "lost"

