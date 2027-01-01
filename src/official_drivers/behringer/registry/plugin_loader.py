"""
Audio Copilot

Official Driver Plugin
Behringer

Plugin loader.
"""

from src.official_drivers.behringer.plugin import (
    BEHRINGER_PLUGIN,
    BehringerOfficialPlugin,
)
from src.official_drivers.behringer.registry.plugin_registry import (
    BehringerPluginRegistry,
)


class BehringerPluginLoader:
    """
    Responsável por carregar o Plugin Oficial Behringer.
    """

    def __init__(
        self,
        registry: BehringerPluginRegistry,
    ) -> None:
        self._registry = registry

    @property
    def registry(self) -> BehringerPluginRegistry:
        """
        Retorna o registro utilizado pelo loader.
        """

        return self._registry

    def load(self) -> BehringerOfficialPlugin:
        """
        Carrega o plugin oficial da Behringer.
        """

        self._registry.register(BEHRINGER_PLUGIN)
        return BEHRINGER_PLUGIN

    def unload(self) -> None:
        """
        Remove o plugin oficial do registro.
        """

        self._registry.unregister(
            BEHRINGER_PLUGIN.metadata.plugin_id,
        )

    def reload(self) -> BehringerOfficialPlugin:
        """
        Recarrega o plugin oficial.
        """

        self.unload()
        return self.load()
