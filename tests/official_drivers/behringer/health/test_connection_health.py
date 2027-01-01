"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Connection health.
"""

from src.official_drivers.behringer.health.connection_health import (
    BehringerConnectionHealth,
)


def test_default_state() -> None:
    """
    Deve iniciar com os monitores criados e conexão saudável.
    """

    health = BehringerConnectionHealth()

    assert health.heartbeat is not None
    assert health.latency is not None
    assert health.packet_loss is not None
    assert health.healthy is True
    assert health.average_latency == 0.0
    assert health.packet_loss_percentage == 0.0


def test_start_starts_heartbeat_monitor() -> None:
    """
    Deve iniciar o monitor de heartbeat.
    """

    health = BehringerConnectionHealth()

    health.start()

    assert health.heartbeat.monitoring is True
    assert health.healthy is True


def test_stop_stops_heartbeat_monitor() -> None:
    """
    Deve interromper o monitoramento.
    """

    health = BehringerConnectionHealth()

    health.start()
    health.stop()

    assert health.heartbeat.monitoring is False


def test_reset_clears_all_monitors() -> None:
    """
    Deve reiniciar todos os monitores.
    """

    health = BehringerConnectionHealth()

    health.start()

    health.latency.record(10.0)
    health.latency.record(20.0)

    health.packet_loss.register_sent(10)
    health.packet_loss.register_received(7)

    health.reset()

    assert health.heartbeat.monitoring is False
    assert health.heartbeat.last_heartbeat is None

    assert health.latency.count == 0
    assert health.average_latency == 0.0

    assert health.packet_loss.sent_packets == 0
    assert health.packet_loss.received_packets == 0
    assert health.packet_loss_percentage == 0.0


def test_average_latency_property() -> None:
    """
    Deve retornar a média de latência.
    """

    health = BehringerConnectionHealth()

    health.latency.record(10.0)
    health.latency.record(20.0)
    health.latency.record(30.0)

    assert health.average_latency == 20.0


def test_packet_loss_percentage_property() -> None:
    """
    Deve retornar corretamente o percentual de perda.
    """

    health = BehringerConnectionHealth()

    health.packet_loss.register_sent(20)
    health.packet_loss.register_received(15)

    assert health.packet_loss_percentage == 25.0


def test_healthy_returns_false_when_heartbeat_times_out() -> None:
    """
    Deve indicar conexão não saudável após timeout.
    """

    health = BehringerConnectionHealth()

    health.heartbeat.monitoring = True
    health.heartbeat.last_heartbeat = None

    assert health.healthy is False


def test_repr_contains_main_information() -> None:
    """
    Deve gerar uma representação textual útil.
    """

    health = BehringerConnectionHealth()

    representation = repr(health)

    assert "BehringerConnectionHealth" in representation
    assert "healthy=" in representation
    assert "latency=" in representation
    assert "packet_loss=" in representation
