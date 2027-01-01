"""
Audio Copilot

Official Driver Plugin
Soundcraft

Connection Health Tests.
"""

from src.official_drivers.soundcraft.health.connection_health import (
    ConnectionHealth,
)
from src.official_drivers.soundcraft.health.heartbeat_monitor import (
    HeartbeatMonitor,
)
from src.official_drivers.soundcraft.health.latency_monitor import (
    LatencyMonitor,
)
from src.official_drivers.soundcraft.health.packet_loss_monitor import (
    PacketLossMonitor,
)


def test_initial_state() -> None:
    """
    Deve criar todos os monitores e iniciar
    em estado não saudável.
    """
    health = ConnectionHealth()

    assert isinstance(
        health.heartbeat,
        HeartbeatMonitor,
    )
    assert isinstance(
        health.latency,
        LatencyMonitor,
    )
    assert isinstance(
        health.packet_loss,
        PacketLossMonitor,
    )

    assert health.healthy is False


def test_start_sets_connection_as_healthy() -> None:
    """
    Deve iniciar o monitoramento.
    """
    health = ConnectionHealth()

    health.start()

    assert health.healthy is True
    assert health.heartbeat.running is True


def test_stop_sets_connection_as_unhealthy() -> None:
    """
    Deve interromper o monitoramento.
    """
    health = ConnectionHealth()

    health.start()
    health.stop()

    assert health.healthy is False
    assert health.heartbeat.running is False


def test_reset_resets_all_monitors() -> None:
    """
    Deve reiniciar todos os monitores.
    """
    health = ConnectionHealth()

    health.start()

    health.latency.register(10.0)
    health.packet_loss.register_sent(10)
    health.packet_loss.register_lost(2)

    health.reset()

    assert health.healthy is False
    assert health.heartbeat.running is False
    assert health.heartbeat.last_heartbeat is None

    assert health.latency.count() == 0
    assert health.latency.average == 0.0

    assert health.packet_loss.sent_packets == 0
    assert health.packet_loss.lost_packets == 0
    assert health.packet_loss.loss_percentage == 0.0


def test_repr_contains_class_name() -> None:
    """
    Deve retornar uma representação textual válida.
    """
    health = ConnectionHealth()

    representation = repr(health)

    assert "ConnectionHealth" in representation
    assert "healthy=False" in representation
    assert "latency=0.0" in representation
    assert "loss=0.00%" in representation
