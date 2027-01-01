"""
Tests

Official Driver Plugin
Soundcraft

Tests for state_synchronization.py
"""

from src.official_drivers.soundcraft.state_synchronization import (
    StateSynchronization,
)


def test_initial_state_is_empty():
    sync = StateSynchronization()

    assert len(sync) == 0
    assert sync.state == {}


def test_update_and_get():
    sync = StateSynchronization()

    sync.update("gain", -10.5)

    assert sync.get("gain") == -10.5


def test_get_default_value():
    sync = StateSynchronization()

    assert sync.get("unknown") is None
    assert sync.get("unknown", 123) == 123


def test_exists():
    sync = StateSynchronization()

    sync.update("mute", True)

    assert sync.exists("mute") is True
    assert sync.exists("gain") is False


def test_contains_operator():
    sync = StateSynchronization()

    sync.update("pan", 25)

    assert "pan" in sync
    assert "gain" not in sync


def test_remove_existing_key():
    sync = StateSynchronization()

    sync.update("gain", 5)
    sync.remove("gain")

    assert sync.exists("gain") is False
    assert len(sync) == 0


def test_remove_unknown_key_does_not_raise():
    sync = StateSynchronization()

    sync.remove("unknown")

    assert len(sync) == 0


def test_clear():
    sync = StateSynchronization()

    sync.update("gain", 1)
    sync.update("mute", False)

    assert len(sync) == 2

    sync.clear()

    assert len(sync) == 0
    assert sync.state == {}


def test_synchronize_replaces_state():
    sync = StateSynchronization()

    sync.update("gain", 1)

    sync.synchronize(
        {
            "mute": True,
            "pan": -20,
        }
    )

    assert len(sync) == 2
    assert sync.get("gain") is None
    assert sync.get("mute") is True
    assert sync.get("pan") == -20


def test_state_returns_copy():
    sync = StateSynchronization()

    sync.update("gain", 10)

    state = sync.state
    state["gain"] = 999

    assert sync.get("gain") == 10


def test_synchronize_creates_deep_copy():
    sync = StateSynchronization()

    original = {
        "eq": {
            "low": -3,
        }
    }

    sync.synchronize(original)

    original["eq"]["low"] = 100

    assert sync.get("eq")["low"] == -3


def test_len_operator():
    sync = StateSynchronization()

    assert len(sync) == 0

    sync.update("gain", 1)
    sync.update("mute", False)

    assert len(sync) == 2
