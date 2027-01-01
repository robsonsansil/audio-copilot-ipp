"""
Audio Copilot

Official Driver Plugin
Behringer

Reconnect event.
"""

from dataclasses import dataclass, field
from datetime import datetime

from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


@dataclass(slots=True, frozen=True)
class BehringerReconnectEvent:
    """
    Evento emitido quando uma tentativa de reconexão é
    iniciada ou concluída para uma console Behringer.

    Este evento será utilizado futuramente pelo Console Driver
    Framework para acompanhar o processo de reconexão e
    notificar os demais componentes do sistema.
    """

    console: ConsoleInfo

    attempt: int

    success: bool = False

    timestamp: datetime = field(default_factory=datetime.now)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"model='{self.console.model}', "
            f"ip='{self.console.ip_address}', "
            f"attempt={self.attempt}, "
            f"success={self.success}, "
            f"timestamp={self.timestamp.isoformat()})"
        )
