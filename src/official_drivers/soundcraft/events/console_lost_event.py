"""
Audio Copilot

Official Driver Plugin
Soundcraft

Console Lost Event.
"""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class ConsoleLostEvent:
    """
    Representa o evento de perda de comunicação
    com uma console Soundcraft.

    Nesta primeira implementação o evento apenas
    armazena as informações básicas da console
    perdida.
    """

    manufacturer: str

    family: str

    model: str

    address: str

    port: int

    timestamp: datetime = field(default_factory=datetime.now)

    @property
    def identifier(self) -> str:
        """
        Retorna um identificador textual da
        console perdida.
        """
        return (
            f"{self.manufacturer} "
            f"{self.family} "
            f"{self.model}"
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer}', "
            f"family='{self.family}', "
            f"model='{self.model}', "
            f"address='{self.address}', "
            f"port={self.port})"
        )
