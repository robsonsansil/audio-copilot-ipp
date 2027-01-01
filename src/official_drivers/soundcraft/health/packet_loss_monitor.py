"""
Audio Copilot

Official Driver Plugin
Soundcraft

Packet Loss Monitor.
"""


class PacketLossMonitor:
    """
    Responsável por monitorar a perda de pacotes
    durante a comunicação com uma console
    Soundcraft.

    Nesta primeira implementação apenas os
    contadores são mantidos em memória.
    """

    def __init__(self) -> None:
        self._sent_packets = 0
        self._lost_packets = 0

    @property
    def sent_packets(self) -> int:
        """
        Retorna a quantidade de pacotes enviados.
        """
        return self._sent_packets

    @property
    def lost_packets(self) -> int:
        """
        Retorna a quantidade de pacotes perdidos.
        """
        return self._lost_packets

    @property
    def received_packets(self) -> int:
        """
        Retorna a quantidade de pacotes recebidos.
        """
        return self._sent_packets - self._lost_packets

    @property
    def loss_percentage(self) -> float:
        """
        Retorna o percentual de perda de pacotes.
        """
        if self._sent_packets == 0:
            return 0.0

        return (
            self._lost_packets
            / self._sent_packets
        ) * 100.0

    def register_sent(self, count: int = 1) -> None:
        """
        Registra pacotes enviados.
        """
        self._sent_packets += count

    def register_lost(self, count: int = 1) -> None:
        """
        Registra pacotes perdidos.
        """
        self._lost_packets += count

    def reset(self) -> None:
        """
        Reinicia completamente o monitor.
        """
        self._sent_packets = 0
        self._lost_packets = 0

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"sent={self.sent_packets}, "
            f"lost={self.lost_packets}, "
            f"loss={self.loss_percentage:.2f}%)"
        )
