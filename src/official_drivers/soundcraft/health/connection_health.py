"""
Audio Copilot

Official Driver Plugin
Soundcraft

Connection Health.
"""

from .heartbeat_monitor import HeartbeatMonitor
from .latency_monitor import LatencyMonitor
from .packet_loss_monitor import PacketLossMonitor


class ConnectionHealth:
    """
    Consolida as informações de saúde da conexão
    com uma console Soundcraft.

    Nesta primeira implementação a classe apenas
    agrega os monitores responsáveis pelo
    heartbeat, latência e perda de pacotes.
    """

    def __init__(self) -> None:
        self._heartbeat = HeartbeatMonitor()
        self._latency = LatencyMonitor()
        self._packet_loss = PacketLossMonitor()

    @property
    def heartbeat(self) -> HeartbeatMonitor:
        """
        Retorna o monitor de heartbeat.
        """
        return self._heartbeat

    @property
    def latency(self) -> LatencyMonitor:
        """
        Retorna o monitor de latência.
        """
        return self._latency

    @property
    def packet_loss(self) -> PacketLossMonitor:
        """
        Retorna o monitor de perda de pacotes.
        """
        return self._packet_loss

    @property
    def healthy(self) -> bool:
        """
        Indica se a conexão está saudável.

        Nesta implementação considera-se saudável
        quando o monitor de heartbeat está em
        execução.
        """
        return self._heartbeat.running

    def start(self) -> None:
        """
        Inicia o monitoramento da conexão.
        """
        self._heartbeat.start()

    def stop(self) -> None:
        """
        Encerra o monitoramento da conexão.
        """
        self._heartbeat.stop()

    def reset(self) -> None:
        """
        Reinicia completamente todos os monitores.
        """
        self._heartbeat.reset()
        self._latency.reset()
        self._packet_loss.reset()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"healthy={self.healthy}, "
            f"latency={self.latency.average}, "
            f"loss={self.packet_loss.loss_percentage:.2f}%)"
        )
