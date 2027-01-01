"""
Tests

Official Driver Plugin
Soundcraft

Tests for broadcast.py
"""

from src.official_drivers.soundcraft.discovery.broadcast import Broadcast


def test_create_broadcast():
    broadcast = Broadcast()

    assert isinstance(broadcast, Broadcast)


def test_default_port():
    broadcast = Broadcast()

    assert broadcast.port == Broadcast.DEFAULT_PORT


def test_default_timeout():
    broadcast = Broadcast()

    assert broadcast.timeout == Broadcast.DEFAULT_TIMEOUT


def test_custom_port_and_timeout():
    broadcast = Broadcast(
        port=5000,
        timeout=10.0,
    )

    assert broadcast.port == 5000
    assert broadcast.timeout == 10.0


def test_running_initially_false():
    broadcast = Broadcast()

    assert broadcast.running is False


def test_start():
    broadcast = Broadcast()

    broadcast.start()

    assert broadcast.running is True


def test_stop():
    broadcast = Broadcast()

    broadcast.start()
    broadcast.stop()

    assert broadcast.running is False


def test_reset():
    broadcast = Broadcast()

    broadcast.start()

    assert broadcast.running is True

    broadcast.reset()

    assert broadcast.running is False


def test_discover_returns_empty_list():
    broadcast = Broadcast()

    devices = broadcast.discover()

    assert isinstance(devices, list)
    assert devices == []


def test_repr():
    broadcast = Broadcast(
        port=9000,
        timeout=5.0,
    )

    text = repr(broadcast)

    assert "Broadcast" in text
    assert "9000" in text
    assert "5.0" in text
    assert "running=False" in text


def test_repr_after_start():
    broadcast = Broadcast()

    broadcast.start()

    text = repr(broadcast)

    assert "running=True" in text
