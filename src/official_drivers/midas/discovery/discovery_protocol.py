"""
Audio Copilot

Official Driver Plugin
Midas

Discovery protocol.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class MidasDiscoveryProtocol:
    """
    Representa o protocolo de descoberta utilizado pelas
    consoles Midas.

    Nesta implementação inicial a classe apenas descreve os
    parâmetros básicos do protocolo. Futuramente será
    integrada ao mecanismo de descoberta automática do
    Console Driver Framework.
    """

    name: str = "MIDAS Discovery"

    transport: str = "UDP"

    port: int = 10024

    broadcast_address: str = "255.255.255.255"

    multicast: bool = False

    enabled: bool = True

    def endpoint(self) -> str:
        """
        Retorna o endpoint padrão do protocolo.
        """

        return (
            f"{self.broadcast_address}:"
            f"{self.port}"
        )

    def is_enabled(self) -> bool:
        """
        Indica se o protocolo está habilitado.
        """

        return self.enabled

    def uses_multicast(self) -> bool:
        """
        Indica se o protocolo utiliza multicast.
        """

        return self.multicast

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"name='{self.name}', "
            f"transport='{self.transport}', "
            f"port={self.port}, "
            f"enabled={self.enabled})"
        )
