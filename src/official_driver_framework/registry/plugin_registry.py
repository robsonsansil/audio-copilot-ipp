"""
Audio Copilot

Official Driver Framework

Plugin Registry.
"""

from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
)


class PluginRegistry:
    """
    Registro de Plugins Oficiais.

    ResponsÃ¡vel por armazenar os plugins
    carregados pelo Official Driver Framework.
    """

    def __init__(self) -> None:
        self._plugins: dict[str, OfficialDriverPlugin] = {}

    def register(
        self,
        plugin: OfficialDriverPlugin,
    ) -> None:
        """
        Registra um plugin.
        """
        self._plugins[plugin.plugin_id] = plugin

    def unregister(self, plugin_id: str) -> None:
        """
        Remove um plugin do registro.
        """
        self._plugins.pop(plugin_id, None)

    def get(
        self,
        plugin_id: str,
    ) -> OfficialDriverPlugin | None:
        """
        Retorna um plugin pelo identificador.
        """
        return self._plugins.get(plugin_id)

    def exists(self, plugin_id: str) -> bool:
        """
        Verifica se um plugin estÃ¡ registrado.
        """
        return plugin_id in self._plugins

    def clear(self) -> None:
        """
        Remove todos os plugins registrados.
        """
        self._plugins.clear()

    def count(self) -> int:
        """
        Retorna a quantidade de plugins registrados.
        """
        return len(self._plugins)

    def all(self) -> tuple[OfficialDriverPlugin, ...]:
        """
        Retorna todos os plugins registrados.
        """
        return tuple(self._plugins.values())

    def plugin_ids(self) -> tuple[str, ...]:
        """
        Retorna todos os identificadores registrados.
        """
        return tuple(self._plugins.keys())

    def __len__(self) -> int:
        return len(self._plugins)

    def __contains__(self, plugin_id: str) -> bool:
        return plugin_id in self._plugins


__all__ = [
    "PluginRegistry",
]

