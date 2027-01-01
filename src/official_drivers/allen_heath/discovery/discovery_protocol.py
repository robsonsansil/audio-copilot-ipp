"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Discovery protocol.
"""

from dataclasses import dataclass, field

from official_driver_framework.metadata import (
    OfficialDriverMetadata,
)

from src.official_drivers.allen_heath.metadata import (
    ALLEN_HEATH_METADATA,
)


@dataclass(slots=True)
class AllenHeathDiscoveryProtocol:
    """
    Protocolo de descoberta de consoles Allen & Heath.

    Nesta implementação inicial a classe apenas representa
    o protocolo utilizado pelo mecanismo de descoberta.

    Futuramente será integrada ao Official Driver Framework
    para implementar os protocolos oficiais de descoberta,
    comunicação em rede, identificação automática das
    consoles e troca de informações durante o processo
    de conexão.
    """

    metadata: OfficialDriverMetadata = field(
        default_factory=lambda: ALLEN_HEATH_METADATA,
    )

    protocol_name: str = "Allen & Heath Discovery"

    version: str = "1.0"

    @property
    def manufacturer(self) -> str:
        """
        Retorna o fabricante.
        """
        return self.metadata.manufacturer

    @property
    def plugin_name(self) -> str:
        """
        Retorna o nome do plugin.
        """
        return self.metadata.plugin_name

    @property
    def plugin_version(self) -> str:
        """
        Retorna a versão do plugin.
        """
        return self.metadata.version

    @property
    def supported_families(self) -> tuple[str, ...]:
        """
        Famílias suportadas pelo plugin.
        """
        return self.metadata.supported_families

    @property
    def supported_models(self) -> tuple[str, ...]:
        """
        Modelos suportados pelo plugin.
        """
        return self.metadata.supported_models

    @property
    def protocol(self) -> str:
        """
        Retorna o nome do protocolo.
        """
        return self.protocol_name

    @property
    def protocol_version(self) -> str:
        """
        Retorna a versão do protocolo.
        """
        return self.version

    @property
    def supports_broadcast(self) -> bool:
        """
        Indica se o protocolo suporta broadcast.
        """
        return True

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"protocol='{self.protocol_name}', "
            f"version='{self.version}')"
        )


__all__ = [
    "AllenHeathDiscoveryProtocol",
]

