"""
Audio Copilot

Official Driver Plugin
Behringer

Connection health.
"""

from dataclasses import dataclass, field

from .heartbeat_monitor import (
    BehringerHeartbeatMonitor,
)
from .latency_monitor import (
    BehringerLatencyMonitor,
)
from .packet_loss_monitor import (
    BehringerPacketLossMonitor,
)


@dataclass(slots=True)
class BehringerConnectionHealth:
    """
    Responsável por consolidar as informações de saúde da
    conexão com uma console Behringer.

    Esta classe reúne os monitores de heartbeat, latência e
    perda de pacotes, oferecendo uma visão única do estado da
    conexão.
    """

    heartbeat: BehringerHeartbeatMonitor = field(
        default_factory=BehringerHeartbeatMonitor,
    )

    latency: BehringerLatencyMonitor = field(
        default_factory=BehringerLatencyMonitor,
    )

    packet_loss: BehringerPacketLossMonitor = field(
        default_factory=BehringerPacketLossMonitor,
    )

    def start(self) -> None:
        """
        Inicia o monitoramento da conexão.
        """

        self.heartbeat.start()

    def stop(self) -> None:
        """
        Interrompe o monitoramento da conexão.
        """

        self.heartbeat.stop()

    def reset(self) -> None:
        """
        Reinicia todos os monitores.
        """

        self.heartbeat.reset()
        self.latency.clear()
        self.packet_loss.reset()

    @property
    def healthy(self) -> bool:
        """
        Indica se a conexão está saudável.

        Nesta implementação inicial a conexão é considerada
        saudável quando não há timeout de heartbeat.
        """

        return not self.heartbeat.has_timed_out()

    @property
    def average_latency(self) -> float:
        """
        Retorna a latência média registrada.
        """

        return self.latency.average_latency

    @property
    def packet_loss_percentage(self) -> float:
        """
        Retorna o percentual de perda de pacotes.
        """

        return self.packet_loss.loss_percentage

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"healthy={self.healthy}, "
            f"latency={self.average_latency:.2f} ms, "
            f"packet_loss={self.packet_loss_percentage:.2f}%)"
        )
