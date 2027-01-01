"""
Tests

Audio Copilot

Device Discovery Engine

DiscoveryState enumeration.
"""

from src.discovery.enums.discovery_state import DiscoveryState


def test_discovery_state_is_enum() -> None:
    """
    Garante que DiscoveryState possua todos os estados esperados.
    """

    assert len(DiscoveryState) == 7


def test_idle() -> None:
    assert DiscoveryState.IDLE.value == "idle"


def test_starting() -> None:
    assert DiscoveryState.STARTING.value == "starting"


def test_scanning() -> None:
    assert DiscoveryState.SCANNING.value == "scanning"


def test_discovering() -> None:
    assert DiscoveryState.DISCOVERING.value == "discovering"


def test_completed() -> None:
    assert DiscoveryState.COMPLETED.value == "completed"


def test_cancelled() -> None:
    assert DiscoveryState.CANCELLED.value == "cancelled"


def test_failed() -> None:
    assert DiscoveryState.FAILED.value == "failed"


def test_str_returns_value() -> None:
    """
    __str__ deve retornar o valor textual do enum.
    """

    assert str(DiscoveryState.SCANNING) == "scanning"
    assert str(DiscoveryState.COMPLETED) == "completed"

