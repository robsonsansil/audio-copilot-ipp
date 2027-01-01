"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Plugin validator.
"""

from official_driver_framework.registry.plugin_validator import (
    PluginValidator,
)


class AllenHeathPluginValidator(PluginValidator):
    """
    Validador do Plugin Oficial da Allen & Heath.

    Especialização do PluginValidator do
    Official Driver Framework.
    """

    pass


__all__ = [
    "AllenHeathPluginValidator",
]

