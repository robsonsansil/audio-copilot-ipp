"""
Audio Copilot

Official Driver Plugin
Midas

Packet loss monitor tests.
"""

from src.official_drivers.midas.health.packet_loss_monitor import (
    MidasPacketLossMonitor,
)


def create_monitor() -> MidasPacketLossMonitor:
    """
    Cria um monitor de perda de pacotes para testes.
    """

    return MidasPacketLossMonitor()


def test_register_sent() -> None:
    """
    Deve registrar pacotes enviados.
    """

    monitor = create_monitor()

    monitor.register_sent()

    assert monitor.packets_sent == 1


def test_register_loss() -> None:
    """
    Deve registrar pacotes perdidos.
    """

    monitor = create_monitor()

    monitor.register_loss()

    assert monitor.packets_lost == 1


def test_loss_rate() -> None:
    """
    Deve calcular a taxa de perda de pacotes.
    """

    monitor = create_monitor()

    monitor.register_sent(10)
    monitor.register_loss(2)

    assert monitor.loss_rate() == 0.2


def test_loss_rate_without_packets() -> None:
    """
    Deve retornar zero quando nenhum pacote foi enviado.
    """

    monitor = create_monitor()

    assert monitor.loss_rate() == 0.0


def test_reset() -> None:
    """
    Deve reiniciar os contadores do monitor.
    """

    monitor = create_monitor()

    monitor.register_sent(20)
    monitor.register_loss(5)

    monitor.reset()

    assert monitor.packets_sent == 0
    assert monitor.packets_lost == 0
    assert monitor.loss_rate() == 0.0


def test_has_packet_loss() -> None:
    """
    Deve indicar quando existe perda de pacotes.
    """

    monitor = create_monitor()

    monitor.register_loss()

    assert monitor.has_packet_loss() is True


def test_has_no_packet_loss() -> None:
    """
    Deve indicar quando não existe perda de pacotes.
    """

    monitor = create_monitor()

    assert monitor.has_packet_loss() is False


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    monitor = create_monitor()

    monitor.register_sent(10)
    monitor.register_loss(2)

    representation = repr(monitor)

    assert "MidasPacketLossMonitor" in representation
    assert "sent=10" in representation
    assert "lost=2" in representation
    assert "loss_rate=0.200" in representation
