"""
Audio Copilot

Official Driver Plugin
Behringer

Plugin registry.
"""

from typing import Dict

from src.official_drivers.behringer.plugin import (
    BEHRINGER_PLUGIN,
    BehringerOfficialPlugin,
)


class BehringerPluginRegistry:
    """
    Registro do Plugin Oficial Behringer.
    """

    def __init__(self) -> None:
        self._plugins: Dict[str, BehringerOfficialPlugin] = {}

    def register(
        self,
        plugin: BehringerOfficialPlugin,
    ) -> None:
        """
        Registra um plugin.
        """

        self._plugins[plugin.metadata.plugin_id] = plugin

    def unregister(
        self,
        plugin_id: str,
    ) -> None:
        """
        Remove um plugin do registro.
        """

        self._plugins.pop(plugin_id, None)

    def get(
        self,
        plugin_id: str,
    ) -> BehringerOfficialPlugin | None:
        """
        Retorna um plugin pelo ID.
        """

        return self._plugins.get(plugin_id)

    def all(self) -> Dict[str, BehringerOfficialPlugin]:
        """
        Retorna todos os plugins registrados.
        """

        return dict(self._plugins)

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


BEHRINGER_PLUGIN_REGISTRY = BehringerPluginRegistry()
