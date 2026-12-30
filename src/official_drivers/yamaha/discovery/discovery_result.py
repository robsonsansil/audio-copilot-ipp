"""
Audio Copilot

Official Driver Plugin
Yamaha

Discovery result.
"""

from dataclasses import dataclass

from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)


@dataclass(slots=True, frozen=True)
class DiscoveryResult:
    """
    Resultado da descoberta de uma console Yamaha.

    Nesta implementaÃ§Ã£o inicial esta classe atua apenas como
    um contÃªiner de informaÃ§Ãµes bÃ¡sicas da console
    descoberta.

    Futuramente poderÃ¡ armazenar informaÃ§Ãµes adicionais,
    como capacidades, versÃ£o de firmware, protocolo,
    latÃªncia, estado da conexÃ£o e demais metadados.
    """

    manufacturer: str = MANUFACTURER
    model: str = ""
    ip_address: str = ""
    mac_address: str = ""
    hostname: str = ""
    firmware_version: str = ""

    @property
    def discovered(self) -> bool:
        """
        Indica se uma console foi descoberta.
        """

        return bool(self.ip_address)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer}', "
            f"model='{self.model}', "
            f"ip='{self.ip_address}')"
        )


