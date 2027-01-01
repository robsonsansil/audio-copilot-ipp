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
    Modelo contendo informações sobre a descoberta de uma
    console Yamaha.

    Nesta implementação inicial esta classe atua apenas
    como um contêiner de informações básicas da descoberta.

    Futuramente poderá armazenar informações adicionais,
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



