"""
Audio Copilot

Official Driver Plugin
Soundcraft

Plugin registry.
"""

from official_driver_framework.registry.plugin_registry import (
    PluginRegistry,
)


class SoundcraftPluginRegistry(PluginRegistry):
    """
    Registro do Plugin Oficial da Soundcraft.

    Especialização do PluginRegistry do
    Official Driver Framework.
    """

    def __init__(self) -> None:
        super().__init__()


__all__ = [
    "SoundcraftPluginRegistry",
]

