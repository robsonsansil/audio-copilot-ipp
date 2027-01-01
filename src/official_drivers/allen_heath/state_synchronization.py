"""
Audio Copilot

Official Driver Plugin
Allen & Heath

State synchronization.
"""

from dataclasses import dataclass, field

from official_driver_framework.metadata import (
    OfficialDriverMetadata,
)

from src.official_drivers.allen_heath.metadata import (
    ALLEN_HEATH_METADATA,
)


@dataclass(slots=True)
class AllenHeathStateSynchronization:
    """
    Responsável pela sincronização de estado das consoles
    Allen & Heath.
    """

    metadata: OfficialDriverMetadata = field(
        default_factory=lambda: ALLEN_HEATH_METADATA,
    )

    synchronized: bool = False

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

    def synchronize(self) -> bool:
        """
        Executa a sincronização.

        Nesta implementação inicial apenas marca o estado
        como sincronizado.
        """
        self.synchronized = True
        return self.synchronized

    def is_synchronized(self) -> bool:
        """
        Indica se a sincronização foi concluída.
        """
        return self.synchronized

    def reset(self) -> None:
        """
        Reinicia o estado da sincronização.
        """
        self.synchronized = False

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"plugin='{self.plugin_name}', "
            f"synchronized={self.synchronized})"
        )


__all__ = [
    "AllenHeathStateSynchronization",
]

