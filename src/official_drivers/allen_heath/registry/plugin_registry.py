"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Plugin registry.
"""

from official_driver_framework.registry.plugin_registry import (
    PluginRegistry,
)


class AllenHeathPluginRegistry(PluginRegistry):
    """
    Registro do Plugin Oficial da Allen & Heath.

    Especialização do PluginRegistry do
    Official Driver Framework.
    """

    pass


__all__ = [
    "AllenHeathPluginRegistry",
]

