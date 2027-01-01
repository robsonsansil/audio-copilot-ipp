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

    Nesta implementação inicial esta classe atua apenas como
    um contêiner de informações básicas da console
    descoberta.

    Futuramente poderá armazenar informações adicionais,
    como capacidades, versão de firmware, protocolo,
    latência, estado da conexão e demais metadados.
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



