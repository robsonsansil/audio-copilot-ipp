"""
Audio Copilot

Official Driver Plugin
Midas

Heartbeat monitor.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class MidasHeartbeatMonitor:
    """
    Responsável pelo monitoramento do mecanismo de heartbeat
    das consoles Midas.

    Nesta implementação inicial o monitor controla apenas o
    estado lógico do heartbeat e a quantidade de falhas
    consecutivas. Futuramente será integrado ao Console
    Driver Framework para monitoramento contínuo da conexão,
    geração automática de eventos, detecção de falhas e
    acionamento das políticas de reconexão.
    """

    heartbeat_received: bool = False

    consecutive_failures: int = 0

    timeout: float = 5.0

    def received(self) -> None:
        """
        Registra o recebimento de um heartbeat.
        """

        self.heartbeat_received = True
        self.consecutive_failures = 0

    def missed(self) -> None:
        """
        Registra a ausência de um heartbeat.
        """

        self.heartbeat_received = False
        self.consecutive_failures += 1

    def reset(self) -> None:
        """
        Reinicia o estado do monitor.
        """

        self.heartbeat_received = False
        self.consecutive_failures = 0

    def is_alive(self) -> bool:
        """
        Indica se a console está respondendo ao heartbeat.
        """

        return self.heartbeat_received

    def has_failures(self) -> bool:
        """
        Indica se existem falhas consecutivas registradas.
        """

        return self.consecutive_failures > 0

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"alive={self.heartbeat_received}, "
            f"failures={self.consecutive_failures}, "
            f"timeout={self.timeout})"
        )
