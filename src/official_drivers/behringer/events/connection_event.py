"""
Audio Copilot

Official Driver Plugin
Behringer

Connection event.
"""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True, frozen=True)
class BehringerConnectionEvent:
    """
    Evento emitido quando ocorre uma alteração no estado da
    conexão com uma console Behringer.

    Este evento será utilizado futuramente pelo Console Driver
    Framework para notificar os demais componentes do sistema.
    """

    connected: bool

    timestamp: datetime = field(default_factory=datetime.now)

    message: str = ""

    def is_connected(self) -> bool:
        """
        Indica se o evento representa uma conexão ativa.
        """

        return self.connected

    def is_disconnected(self) -> bool:
        """
        Indica se o evento representa uma desconexão.
        """

        return not self.connected

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"connected={self.connected}, "
            f"timestamp={self.timestamp.isoformat()})"
        )
