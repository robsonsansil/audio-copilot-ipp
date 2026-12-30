"""
Audio Copilot

Official Driver Plugin
Yamaha

Connection information model.
"""

from dataclasses import dataclass

from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)


@dataclass(slots=True, frozen=True)
class ConnectionInfo:
    """
    Modelo contendo informaÃ§Ãµes da conexÃ£o com uma
    console Yamaha.

    Nesta implementaÃ§Ã£o inicial esta classe atua apenas
    como um contÃªiner de informaÃ§Ãµes bÃ¡sicas da conexÃ£o.

    Futuramente poderÃ¡ armazenar informaÃ§Ãµes adicionais,
    como latÃªncia, tempo de conexÃ£o, criptografia,
    autenticaÃ§Ã£o, estatÃ­sticas de trÃ¡fego e demais
    metadados.
    """

    manufacturer: str = MANUFACTURER
    ip_address: str = ""
    port: int = 0
    protocol: str = ""
    connected: bool = False

    @property
    def is_connected(self) -> bool:
        """
        Indica se existe uma conexÃ£o ativa.
        """

        return self.connected

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer}', "
            f"ip='{self.ip_address}', "
            f"port={self.port}, "
            f"connected={self.connected})"
        )


