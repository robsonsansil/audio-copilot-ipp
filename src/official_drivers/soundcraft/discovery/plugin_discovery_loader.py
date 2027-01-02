"""
Audio Copilot

Official Driver Plugin
Soundcraft

Plugin Discovery Loader.
"""

from official_driver_framework.discovery.plugin_discovery_loader import (
    PluginDiscoveryLoader,
)

from ..plugin import (
    SoundcraftPlugin,
)


class SoundcraftPluginDiscoveryLoader(
    PluginDiscoveryLoader,
):
    """
    Discovery Loader do Plugin Oficial da
    Soundcraft.

    Especialização do PluginDiscoveryLoader
    do Official Driver Framework.
    """

    def __init__(self) -> None:
        """
        Inicializa o Discovery Loader da
        Soundcraft.
        """
        super().__init__()

        self.plugin_factory = (
            SoundcraftPlugin
        )


__all__ = [
    "SoundcraftPluginDiscoveryLoader",
]
