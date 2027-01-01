"""
Audio Copilot

Official Driver Plugin
Behringer

Heartbeat timeout event.
"""

from dataclasses import dataclass, field
from datetime import datetime

from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


@dataclass(slots=True, frozen=True)
class BehringerHeartbeatTimeoutEvent:
    """
    Evento emitido quando a console deixa de responder aos
    heartbeats dentro do tempo esperado.

    Este evento será utilizado futuramente pelo Console Driver
    Framework para iniciar procedimentos de reconexão e
    notificar os demais componentes do sistema.
    """

    console: ConsoleInfo

    timeout_seconds: float

    timestamp: datetime = field(default_factory=datetime.now)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"model='{self.console.model}', "
            f"ip='{self.console.ip_address}', "
            f"timeout={self.timeout_seconds}, "
            f"timestamp={self.timestamp.isoformat()})"
        )
