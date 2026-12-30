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
    Responsável por instanciar e registrar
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
            Registro onde os plugins serão
            armazenados.

        plugin_factory
            Função responsável por criar uma
            nova instância do plugin.
        """
        self._registry = registry
        self._plugin_factory = plugin_factory

    @property
    def registry(
        self,
    ) -> PluginRegistry:
        """
        Retorna o registro de plugins.
        """
        return self._registry

    def load(
        self,
    ) -> OfficialDriverPlugin:
        """
        Instancia e registra um plugin.

        Returns
        -------
        OfficialDriverPlugin
            Plugin criado e registrado.
        """
        plugin = self._plugin_factory()

        self._registry.register(plugin)

        return plugin

    def unload(
        self,
        plugin_id: str,
    ) -> None:
        """
        Remove um plugin do registro.

        Parameters
        ----------
        plugin_id
            Identificador do plugin.
        """
        self._registry.unregister(
            plugin_id,
        )

    def reload(
        self,
    ) -> OfficialDriverPlugin:
        """
        Recarrega o plugin.

        Returns
        -------
        OfficialDriverPlugin
            Nova instância registrada.
        """
        self._registry.clear()

        return self.load()


__all__ = [
    "PluginLoader",
]
