"""
Audio Copilot

Official Driver Plugin
Midas

Connection health.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class MidasConnectionHealth:
    """
    Responsável por representar o estado de saúde da conexão
    com uma console Midas.

    Nesta implementação inicial a classe mantém apenas
    indicadores básicos de conectividade e qualidade da
    comunicação. Futuramente será integrada ao Console
    Driver Framework para consolidação de métricas,
    monitoramento contínuo, geração de alertas e apoio aos
    mecanismos automáticos de recuperação da conexão.
    """

    connected: bool = False

    heartbeat_ok: bool = False

    latency_ms: float = 0.0

    packet_loss: float = 0.0

    healthy: bool = False

    def update_status(self) -> None:
        """
        Atualiza o estado geral da conexão.
        """

        self.healthy = (
            self.connected
            and self.heartbeat_ok
            and self.packet_loss < 0.05
        )

    def is_healthy(self) -> bool:
        """
        Indica se a conexão está saudável.
        """

        return self.healthy

    def has_packet_loss(self) -> bool:
        """
        Indica se existe perda de pacotes.
        """

        return self.packet_loss > 0.0

    def reset(self) -> None:
        """
        Reinicia os indicadores da conexão.
        """

        self.connected = False
        self.heartbeat_ok = False
        self.latency_ms = 0.0
        self.packet_loss = 0.0
        self.healthy = False

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"connected={self.connected}, "
            f"healthy={self.healthy}, "
            f"latency_ms={self.latency_ms}, "
            f"packet_loss={self.packet_loss})"
        )
