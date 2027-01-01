"""
Audio Copilot

Official Driver Plugin
Midas

Packet loss monitor.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class MidasPacketLossMonitor:
    """
    Responsável pelo monitoramento da perda de pacotes da
    comunicação com consoles Midas.

    Nesta implementação inicial o monitor mantém apenas
    contadores simples de pacotes enviados e perdidos.
    Futuramente será integrado ao Console Driver Framework
    para monitoramento contínuo da qualidade da conexão,
    geração de métricas, alarmes e diagnósticos avançados da
    comunicação.
    """

    packets_sent: int = 0

    packets_lost: int = 0

    def register_sent(
        self,
        count: int = 1,
    ) -> None:
        """
        Registra pacotes enviados.
        """

        self.packets_sent += count

    def register_loss(
        self,
        count: int = 1,
    ) -> None:
        """
        Registra pacotes perdidos.
        """

        self.packets_lost += count

    def loss_rate(self) -> float:
        """
        Retorna a taxa de perda de pacotes.
        """

        if self.packets_sent == 0:
            return 0.0

        return self.packets_lost / self.packets_sent

    def reset(self) -> None:
        """
        Reinicia os contadores do monitor.
        """

        self.packets_sent = 0
        self.packets_lost = 0

    def has_packet_loss(self) -> bool:
        """
        Indica se houve perda de pacotes.
        """

        return self.packets_lost > 0

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"sent={self.packets_sent}, "
            f"lost={self.packets_lost}, "
            f"loss_rate={self.loss_rate():.3f})"
        )
