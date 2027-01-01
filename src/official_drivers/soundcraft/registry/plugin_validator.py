"""
Audio Copilot

Official Driver Plugin
Soundcraft

Plugin validator.
"""

from official_driver_framework.registry.plugin_validator import (
    PluginValidator,
)


class SoundcraftPluginValidator(PluginValidator):
    """
    Validador do Plugin Oficial da Soundcraft.

    Especialização do PluginValidator do
    Official Driver Framework.
    """

    def __init__(self) -> None:
        super().__init__()


__all__ = [
    "SoundcraftPluginValidator",
]

