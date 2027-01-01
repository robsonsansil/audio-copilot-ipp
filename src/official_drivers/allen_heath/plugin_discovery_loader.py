"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Plugin Discovery Loader.
"""

from official_driver_framework.discovery.plugin_discovery_loader import (
    OfficialDriverPluginDiscoveryLoader,
)

from .plugin import (
    AllenHeathPlugin,
)


class AllenHeathPluginDiscoveryLoader(
    OfficialDriverPluginDiscoveryLoader,
):
    """
    Discovery Loader do Plugin Oficial da
    Allen & Heath.

    Especialização do OfficialDriverPluginDiscoveryLoader
    do Official Driver Framework.
    """

    def __init__(self) -> None:
        super().__init__(
            plugin_factory=AllenHeathPlugin,
        )


__all__ = [
    "AllenHeathPluginDiscoveryLoader",
]

