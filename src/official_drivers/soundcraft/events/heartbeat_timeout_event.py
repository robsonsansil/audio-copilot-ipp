"""
Audio Copilot

Official Driver Plugin
Soundcraft

Heartbeat Timeout Event.
"""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class HeartbeatTimeoutEvent:
    """
    Representa um evento de timeout do heartbeat
    durante a comunicação com uma console
    Soundcraft.

    Nesta primeira implementação o evento apenas
    armazena informações básicas do timeout.
    """

    address: str

    port: int

    timeout: float

    timestamp: datetime = field(default_factory=datetime.now)

    @property
    def identifier(self) -> str:
        """
        Retorna um identificador da conexão.
        """
        return f"{self.address}:{self.port}"

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"address='{self.address}', "
            f"port={self.port}, "
            f"timeout={self.timeout})"
        )
