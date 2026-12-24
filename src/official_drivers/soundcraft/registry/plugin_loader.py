"""
Audio Copilot

Official Driver Plugin
Soundcraft

Plugin Loader.
"""

from ..plugin import SoundcraftPlugin
from .plugin_registry import PluginRegistry


class PluginLoader:
    """
    Responsável por carregar Plugins Oficiais.

    Nesta primeira implementação, apenas instancia
    o Plugin Oficial da Soundcraft e o registra.
    """

    def __init__(self, registry: PluginRegistry) -> None:
        self._registry = registry

    @property
    def registry(self) -> PluginRegistry:
        """
        Retorna o registro de plugins.
        """
        return self._registry

    def load(self) -> SoundcraftPlugin:
        """
        Carrega o Plugin Oficial da Soundcraft.
        """
        plugin = SoundcraftPlugin()
        self._registry.register(plugin)
        return plugin

    def unload(self, plugin_id: str) -> None:
        """
        Remove um plugin do registro.
        """
        self._registry.unregister(plugin_id)

    def reload(self) -> SoundcraftPlugin:
        """
        Recarrega o Plugin Oficial da Soundcraft.
        """
        self._registry.clear()
        return self.load()