"""
Audio Copilot

Official Driver Plugin
Behringer

Heartbeat monitor.
"""

from dataclasses import dataclass, field
from datetime import datetime, timedelta


@dataclass(slots=True)
class BehringerHeartbeatMonitor:
    """
    Responsável por monitorar o heartbeat da conexão com uma
    console Behringer.

    Nesta implementação inicial o monitor apenas mantém o
    instante do último heartbeat recebido e informa se houve
    timeout.
    """

    timeout_seconds: float = 10.0

    monitoring: bool = False

    last_heartbeat: datetime | None = None

    def start(self) -> None:
        """
        Inicia o monitoramento.
        """

        self.monitoring = True
        self.last_heartbeat = datetime.now()

    def stop(self) -> None:
        """
        Interrompe o monitoramento.
        """

        self.monitoring = False

    def heartbeat(self) -> None:
        """
        Registra o recebimento de um heartbeat.
        """

        self.last_heartbeat = datetime.now()

    def has_timed_out(self) -> bool:
        """
        Verifica se o heartbeat excedeu o tempo limite.
        """

        if not self.monitoring:
            return False

        if self.last_heartbeat is None:
            return True

        return (
            datetime.now() - self.last_heartbeat
            > timedelta(seconds=self.timeout_seconds)
        )

    def reset(self) -> None:
        """
        Reinicia o monitor.
        """

        self.monitoring = False
        self.last_heartbeat = None
