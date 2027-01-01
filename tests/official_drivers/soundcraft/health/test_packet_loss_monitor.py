"""
Tests for Packet Loss Monitor.
"""

from src.official_drivers.soundcraft.health.packet_loss_monitor import (
    PacketLossMonitor,
)


def test_should_create_monitor() -> None:
    monitor = PacketLossMonitor()

    assert monitor.sent_packets == 0
    assert monitor.lost_packets == 0
    assert monitor.received_packets == 0
    assert monitor.loss_percentage == 0.0


def test_register_sent_should_increment_sent_packets() -> None:
    monitor = PacketLossMonitor()

    monitor.register_sent()

    assert monitor.sent_packets == 1
    assert monitor.received_packets == 1


def test_register_sent_with_custom_count() -> None:
    monitor = PacketLossMonitor()

    monitor.register_sent(10)

    assert monitor.sent_packets == 10
    assert monitor.received_packets == 10


def test_register_lost_should_increment_lost_packets() -> None:
    monitor = PacketLossMonitor()

    monitor.register_sent(10)
    monitor.register_lost(2)

    assert monitor.lost_packets == 2
    assert monitor.received_packets == 8


def test_loss_percentage_should_be_calculated_correctly() -> None:
    monitor = PacketLossMonitor()

    monitor.register_sent(20)
    monitor.register_lost(5)

    assert monitor.loss_percentage == 25.0


def test_loss_percentage_should_be_zero_without_sent_packets() -> None:
    monitor = PacketLossMonitor()

    assert monitor.loss_percentage == 0.0


def test_reset_should_restore_initial_state() -> None:
    monitor = PacketLossMonitor()

    monitor.register_sent(15)
    monitor.register_lost(3)

    monitor.reset()

    assert monitor.sent_packets == 0
    assert monitor.lost_packets == 0
    assert monitor.received_packets == 0
    assert monitor.loss_percentage == 0.0


def test_repr_should_contain_main_information() -> None:
    monitor = PacketLossMonitor()

    monitor.register_sent(10)
    monitor.register_lost(2)

    representation = repr(monitor)

    assert "PacketLossMonitor" in representation
    assert "sent=10" in representation
    assert "lost=2" in representation
    assert "loss=20.00%" in representation
