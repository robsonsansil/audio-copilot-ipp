"""
Audio Copilot

Official Driver Plugin
Yamaha

Discovery information model.
"""

from dataclasses import dataclass

from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)


@dataclass(slots=True, frozen=True)
class DiscoveryInfo:
    """
    Modelo contendo informaÃ§Ãµes sobre a descoberta de uma
    console Yamaha.

    Nesta implementaÃ§Ã£o inicial esta classe atua apenas
    como um contÃªiner de informaÃ§Ãµes bÃ¡sicas da descoberta.

    Futuramente poderÃ¡ armazenar informaÃ§Ãµes adicionais,
    como protocolo utilizado, tempo de descoberta,
    interface de rede, prioridade, capacidades detectadas
    e demais metadados.
    """

    manufacturer: str = MANUFACTURER
    hostname: str = ""
    ip_address: str = ""
    mac_address: str = ""
    protocol: str = ""
    discovered: bool = False

    @property
    def is_discovered(self) -> bool:
        """
        Indica se uma console foi descoberta.
        """

        return self.discovered

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer}', "
            f"hostname='{self.hostname}', "
            f"ip='{self.ip_address}', "
            f"discovered={self.discovered})"
        )


