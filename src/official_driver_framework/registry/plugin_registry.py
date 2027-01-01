"""
Audio Copilot

Official Driver Framework

Plugin Registry.
"""

from __future__ import annotations

from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
)


class PluginRegistry:
    """
    Registro de Plugins Oficiais.

    Responsável por armazenar os plugins
    carregados pelo Official Driver Framework.
    """

    def __init__(self) -> None:
        self._plugins: dict[str, OfficialDriverPlugin] = {}

    @property
    def plugins(self) -> dict[str, OfficialDriverPlugin]:
        """
        Retorna os plugins registrados.
        """
        return self._plugins

    @property
    def count(self) -> int:
        """
        Quantidade de plugins registrados.
        """
        return len(self._plugins)

    def register(
        self,
        plugin: OfficialDriverPlugin,
    ) -> None:
        """
        Registra um plugin.
        """
        self._plugins[plugin.plugin_id] = plugin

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
    ) -> OfficialDriverPlugin | None:
        """
        Retorna um plugin pelo identificador.
        """
        return self._plugins.get(plugin_id)

    def contains(
        self,
        plugin_id: str,
    ) -> bool:
        """
        Indica se um plugin está registrado.
        """
        return plugin_id in self._plugins

    def exists(
        self,
        plugin_id: str,
    ) -> bool:
        """
        Alias para contains().
        """
        return self.contains(plugin_id)

    def clear(self) -> None:
        """
        Remove todos os plugins registrados.
        """
        self._plugins.clear()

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
        return self.count

    def __contains__(self, plugin_id: str) -> bool:
        return self.contains(plugin_id)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"count={self.count})"
        )


__all__ = [
    "PluginRegistry",
]

