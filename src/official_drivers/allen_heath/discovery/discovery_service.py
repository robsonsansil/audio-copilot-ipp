"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Discovery service.
"""

from dataclasses import dataclass, field

from official_driver_framework.metadata import (
    OfficialDriverMetadata,
)

from src.official_drivers.allen_heath.metadata import (
    ALLEN_HEATH_METADATA,
)


@dataclass(slots=True)
class AllenHeathDiscoveryService:
    """
    Serviço de descoberta de consoles Allen & Heath.
    """

    metadata: OfficialDriverMetadata = field(
        default_factory=lambda: ALLEN_HEATH_METADATA,
    )

    running: bool = False

    @property
    def manufacturer(self) -> str:
        """
        Fabricante do plugin.
        """
        return self.metadata.manufacturer

    @property
    def plugin_name(self) -> str:
        """
        Nome do plugin.
        """
        return self.metadata.plugin_name

    @property
    def plugin_version(self) -> str:
        """
        Versão do plugin.
        """
        return self.metadata.version

    def start(self) -> None:
        """
        Inicia o serviço.
        """
        self.running = True

    def stop(self) -> None:
        """
        Interrompe o serviço.
        """
        self.running = False

    def is_running(self) -> bool:
        """
        Indica se o serviço está em execução.
        """
        return self.running

    def discover(self) -> list:
        """
        Executa a descoberta de consoles.

        Nesta implementação inicial nenhuma console é retornada.
        """
        return []

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"plugin='{self.plugin_name}', "
            f"running={self.running})"
        )


__all__ = [
    "AllenHeathDiscoveryService",
]

