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
    Modelo contendo informações da conexão com uma
    console Yamaha.

    Nesta implementação inicial esta classe atua apenas
    como um contêiner de informações básicas da conexão.

    Futuramente poderá armazenar informações adicionais,
    como latência, tempo de conexão, criptografia,
    autenticação, estatísticas de tráfego e demais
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
        Indica se existe uma conexão ativa.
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



