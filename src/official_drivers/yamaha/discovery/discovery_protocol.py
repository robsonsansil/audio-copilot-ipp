"""
Audio Copilot

Official Driver Plugin
Yamaha

Discovery protocol.
"""

from dataclasses import dataclass

from src.official_drivers.yamaha.constants import (
    DEFAULT_PROTOCOL,
    MANUFACTURER,
)


@dataclass(slots=True, frozen=True)
class DiscoveryProtocol:
    """
    Protocolo de descoberta utilizado pelo Official Driver Plugin
    da Yamaha.

    Nesta implementaÃ§Ã£o inicial o protocolo possui apenas
    informaÃ§Ãµes descritivas.

    Futuramente esta classe serÃ¡ responsÃ¡vel por implementar:

    - Broadcast UDP;
    - Multicast;
    - mDNS;
    - SSDP;
    - descoberta manual por IP;
    - negociaÃ§Ã£o de capacidades;
    - integraÃ§Ã£o com o Device Discovery Engine.
    """

    manufacturer: str = MANUFACTURER
    protocol_name: str = DEFAULT_PROTOCOL
    protocol_version: str = "1.0"

    def name(self) -> str:
        """
        Retorna o nome do protocolo.
        """

        return self.protocol_name

    def version(self) -> str:
        """
        Retorna a versÃ£o do protocolo.
        """

        return self.protocol_version

    def supports_broadcast(self) -> bool:
        """
        Indica suporte a Broadcast.

        Nesta implementaÃ§Ã£o inicial o recurso ainda não estÃ¡
        disponÃ­vel.
        """

        return False

    def supports_multicast(self) -> bool:
        """
        Indica suporte a Multicast.
        """

        return False

    def supports_mdns(self) -> bool:
        """
        Indica suporte a mDNS.
        """

        return False

    def supports_ssdp(self) -> bool:
        """
        Indica suporte a SSDP.
        """

        return False

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer}', "
            f"protocol='{self.protocol_name}', "
            f"version='{self.protocol_version}')"
        )



