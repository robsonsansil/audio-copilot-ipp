"""
Audio Copilot

Official Driver Plugin
Behringer

Packet loss monitor.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class BehringerPacketLossMonitor:
    """
    Responsável por monitorar a perda de pacotes durante a
    comunicação com uma console Behringer.

    Nesta implementação inicial as estatísticas são mantidas
    apenas em memória.
    """

    sent_packets: int = 0

    received_packets: int = 0

    def register_sent(self, count: int = 1) -> None:
        """
        Registra pacotes enviados.
        """

        self.sent_packets += max(0, count)

    def register_received(
        self,
        count: int = 1,
    ) -> None:
        """
        Registra pacotes recebidos.
        """

        self.received_packets += max(0, count)

    def reset(self) -> None:
        """
        Reinicia as estatísticas.
        """

        self.sent_packets = 0
        self.received_packets = 0

    @property
    def lost_packets(self) -> int:
        """
        Retorna a quantidade de pacotes perdidos.
        """

        return max(
            0,
            self.sent_packets - self.received_packets,
        )

    @property
    def loss_percentage(self) -> float:
        """
        Retorna o percentual de perda de pacotes.
        """

        if self.sent_packets == 0:
            return 0.0

        return (
            self.lost_packets / self.sent_packets
        ) * 100.0
