"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Plugin loader.
"""

from official_driver_framework.registry.plugin_loader import (
    PluginLoader,
)
from official_driver_framework.registry.plugin_registry import (
    PluginRegistry,
)

from ..plugin import AllenHeathPlugin


class AllenHeathPluginLoader(PluginLoader):
    """
    Loader do Plugin Oficial da Allen & Heath.

    Especialização do PluginLoader do
    Official Driver Framework.
    """

    def __init__(
        self,
        registry: PluginRegistry | None = None,
    ) -> None:
        super().__init__(
            registry=registry or PluginRegistry(),
            plugin_factory=AllenHeathPlugin,
        )


__all__ = [
    "AllenHeathPluginLoader",
]

