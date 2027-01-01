"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Packet loss monitor.
"""

from src.official_drivers.behringer.health.packet_loss_monitor import (
    BehringerPacketLossMonitor,
)


def test_default_values() -> None:
    """
    Deve iniciar com os valores padrão.
    """

    monitor = BehringerPacketLossMonitor()

    assert monitor.sent_packets == 0
    assert monitor.received_packets == 0
    assert monitor.lost_packets == 0
    assert monitor.loss_percentage == 0.0


def test_register_sent_packet() -> None:
    """
    Deve registrar pacotes enviados.
    """

    monitor = BehringerPacketLossMonitor()

    monitor.register_sent()

    assert monitor.sent_packets == 1


def test_register_multiple_sent_packets() -> None:
    """
    Deve registrar múltiplos pacotes enviados.
    """

    monitor = BehringerPacketLossMonitor()

    monitor.register_sent(5)

    assert monitor.sent_packets == 5


def test_register_received_packet() -> None:
    """
    Deve registrar pacotes recebidos.
    """

    monitor = BehringerPacketLossMonitor()

    monitor.register_received()

    assert monitor.received_packets == 1


def test_register_multiple_received_packets() -> None:
    """
    Deve registrar múltiplos pacotes recebidos.
    """

    monitor = BehringerPacketLossMonitor()

    monitor.register_received(3)

    assert monitor.received_packets == 3


def test_negative_sent_count_is_ignored() -> None:
    """
    Não deve registrar valores negativos de envio.
    """

    monitor = BehringerPacketLossMonitor()

    monitor.register_sent(-10)

    assert monitor.sent_packets == 0


def test_negative_received_count_is_ignored() -> None:
    """
    Não deve registrar valores negativos de recebimento.
    """

    monitor = BehringerPacketLossMonitor()

    monitor.register_received(-5)

    assert monitor.received_packets == 0


def test_lost_packets_calculation() -> None:
    """
    Deve calcular corretamente a quantidade de pacotes
    perdidos.
    """

    monitor = BehringerPacketLossMonitor()

    monitor.register_sent(100)
    monitor.register_received(92)

    assert monitor.lost_packets == 8


def test_lost_packets_never_negative() -> None:
    """
    A quantidade de pacotes perdidos nunca deve ser negativa.
    """

    monitor = BehringerPacketLossMonitor()

    monitor.register_sent(10)
    monitor.register_received(20)

    assert monitor.lost_packets == 0


def test_loss_percentage_without_packets() -> None:
    """
    Deve retornar 0% quando nenhum pacote foi enviado.
    """

    monitor = BehringerPacketLossMonitor()

    assert monitor.loss_percentage == 0.0


def test_loss_percentage_calculation() -> None:
    """
    Deve calcular corretamente o percentual de perda.
    """

    monitor = BehringerPacketLossMonitor()

    monitor.register_sent(100)
    monitor.register_received(75)

    assert monitor.lost_packets == 25
    assert monitor.loss_percentage == 25.0


def test_reset_statistics() -> None:
    """
    Deve reiniciar todas as estatísticas.
    """

    monitor = BehringerPacketLossMonitor()

    monitor.register_sent(50)
    monitor.register_received(40)

    monitor.reset()

    assert monitor.sent_packets == 0
    assert monitor.received_packets == 0
    assert monitor.lost_packets == 0
    assert monitor.loss_percentage == 0.0
