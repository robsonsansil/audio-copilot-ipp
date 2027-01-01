"""
Audio Copilot

Official Driver Framework

Plugin Factory.
"""

from __future__ import annotations

from typing import Any

from official_driver_framework.official_driver_plugin import OfficialDriverPlugin


class PluginFactory:
    """
    Factory responsible for creating Official Driver Plugin instances.

    The factory delegates plugin construction to the plugin class,
    keeping the rest of the framework independent from concrete
    plugin implementations.
    """

    @staticmethod
    def create(
        plugin_class: type[OfficialDriverPlugin],
        **kwargs: Any,
    ) -> OfficialDriverPlugin:
        """
        Creates an Official Driver Plugin.

        Parameters
        ----------
        plugin_class
            Plugin class to instantiate.

        **kwargs
            Arguments forwarded to the plugin constructor.

        Returns
        -------
        OfficialDriverPlugin
            Instantiated plugin.
        """
        return plugin_class(**kwargs)


__all__ = [
    "PluginFactory",
]

