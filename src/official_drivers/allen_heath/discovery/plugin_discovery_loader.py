"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Plugin Discovery Loader.
"""

from official_driver_framework.discovery.plugin_discovery_loader import (
    PluginDiscoveryLoader,
)


class AllenHeathPluginDiscoveryLoader(
    PluginDiscoveryLoader,
):
    """
    Discovery Loader da Allen & Heath.

    Especialização do PluginDiscoveryLoader
    do Official Driver Framework.
    """

    pass


__all__ = [
    "AllenHeathPluginDiscoveryLoader",
]
