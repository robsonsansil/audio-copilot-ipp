"""
Audio Copilot

Official Driver Framework

Plugin Loader.
"""

from __future__ import annotations

from collections.abc import Callable

from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
)

from .plugin_registry import PluginRegistry


class PluginLoader:
    """
    Responsável por instanciar, carregar e registrar
    Official Driver Plugins.
    """

    def __init__(
        self,
        registry: PluginRegistry,
        plugin_factory: Callable[
            [],
            OfficialDriverPlugin,
        ],
    ) -> None:
        """
        Inicializa o carregador de plugins.

        Parameters
        ----------
        registry
            Registro de plugins.

        plugin_factory
            Factory responsável por criar novas
            instâncias de plugins.
        """
        self._registry = registry
        self._plugin_factory = plugin_factory

    @property
    def registry(self) -> PluginRegistry:
        """
        Retorna o registro de plugins.
        """
        return self._registry

    def load(self) -> OfficialDriverPlugin:
        """
        Cria, carrega e registra um plugin.

        Returns
        -------
        OfficialDriverPlugin
            Plugin carregado.
        """
        plugin = self._plugin_factory()

        plugin.load()

        self._registry.register(plugin)

        return plugin

    def unload(
        self,
        plugin: OfficialDriverPlugin,
    ) -> None:
        """
        Descarrega um plugin e o remove do registro.
        """
        plugin.unload()

        self._registry.unregister(
            plugin.plugin_id,
        )

    def reload(
        self,
        plugin: OfficialDriverPlugin,
    ) -> OfficialDriverPlugin:
        """
        Recarrega um plugin.

        Parameters
        ----------
        plugin
            Plugin atualmente carregado.

        Returns
        -------
        OfficialDriverPlugin
            Nova instância carregada.
        """
        self.unload(plugin)

        return self.load()

    def is_loaded(
        self,
        plugin: OfficialDriverPlugin,
    ) -> bool:
        """
        Indica se um plugin está carregado.
        """
        return plugin.loaded

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"plugins={self.registry.count})"
        )


__all__ = [
    "PluginLoader",
]

