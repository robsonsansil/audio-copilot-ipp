"""
Audio Copilot

Official Driver Plugin
Behringer

Console found event.
"""

from dataclasses import dataclass, field
from datetime import datetime

from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


@dataclass(slots=True, frozen=True)
class BehringerConsoleFoundEvent:
    """
    Evento emitido quando uma console Behringer é localizada
    durante o processo de descoberta na rede.

    Este evento será utilizado futuramente pelo Console Driver
    Framework para notificar os demais componentes do sistema.
    """

    console: ConsoleInfo

    timestamp: datetime = field(default_factory=datetime.now)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"model='{self.console.model}', "
            f"ip='{self.console.ip_address}', "
            f"timestamp={self.timestamp.isoformat()})"
        )
