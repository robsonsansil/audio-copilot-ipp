"""
Audio Copilot

Official Driver Plugin
Soundcraft

Plugin loader.
"""

from official_driver_framework.registry.plugin_loader import (
    PluginLoader,
)
from official_driver_framework.registry.plugin_registry import (
    PluginRegistry,
)

from ..plugin import (
    SoundcraftPlugin,
)


class SoundcraftPluginLoader(PluginLoader):
    """
    Loader do Plugin Oficial da Soundcraft.

    Especialização do PluginLoader do
    Official Driver Framework.
    """

    def __init__(
        self,
        registry: PluginRegistry | None = None,
    ) -> None:
        super().__init__(
            registry=registry or PluginRegistry(),
            plugin_factory=SoundcraftPlugin,
        )


__all__ = [
    "SoundcraftPluginLoader",
]

