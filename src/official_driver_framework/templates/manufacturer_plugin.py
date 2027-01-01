"""
Audio Copilot

Official Driver Framework

Manufacturer Plugin.
"""

from official_driver_framework.metadata import (
    OfficialDriverMetadata,
)
from official_driver_framework.templates.network_plugin import (
    NetworkDriverPlugin,
)


class ManufacturerPlugin(NetworkDriverPlugin):
    """
    Implementação padrão de um Plugin Oficial.

    Pode ser utilizada pela maioria dos fabricantes.
    """

    def __init__(
        self,
        metadata: OfficialDriverMetadata,
    ) -> None:
        super().__init__(metadata=metadata)

    # ---------------------------------------------------------
    # Ciclo de vida padrão
    # ---------------------------------------------------------

    def _do_load(self) -> None:
        """
        Inicialização padrão.
        """

    def _do_unload(self) -> None:
        """
        Finalização padrão.
        """

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer={self.manufacturer!r}, "
            f"plugin={self.plugin_name!r}, "
            f"host={self.host!r}, "
            f"port={self.port!r}, "
            f"protocol={self.protocol!r}, "
            f"version={self.version!r})"
        )


__all__ = [
    "ManufacturerPlugin",
]


