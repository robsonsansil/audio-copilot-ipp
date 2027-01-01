"""
Audio Copilot

Official Driver Plugin
Soundcraft

Reconnect Event.
"""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class ReconnectEvent:
    """
    Representa um evento de tentativa de reconexão
    com uma console Soundcraft.

    Nesta primeira implementação o evento apenas
    armazena as informações básicas da tentativa.
    """

    address: str

    port: int

    attempt: int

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
            f"attempt={self.attempt})"
        )
