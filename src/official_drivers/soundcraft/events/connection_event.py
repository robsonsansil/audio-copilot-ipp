"""
Audio Copilot

Official Driver Plugin
Soundcraft

Connection Event.
"""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class ConnectionEvent:
    """
    Representa um evento relacionado ao estado da
    conexão com uma console Soundcraft.

    Nesta primeira implementação o evento apenas
    armazena informações básicas.
    """

    address: str

    port: int

    connected: bool

    timestamp: datetime = field(default_factory=datetime.now)

    @property
    def is_connected(self) -> bool:
        """
        Indica se o evento representa uma conexão
        estabelecida.
        """
        return self.connected

    @property
    def is_disconnected(self) -> bool:
        """
        Indica se o evento representa uma
        desconexão.
        """
        return not self.connected

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"address='{self.address}', "
            f"port={self.port}, "
            f"connected={self.connected})"
        )
