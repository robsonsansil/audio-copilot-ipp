"""
Audio Copilot

Official Driver Framework

Discovery Service.
"""

from __future__ import annotations

from official_driver_framework.discovery.plugin_discovery_loader import (
    PluginDiscoveryLoader,
)
from official_driver_framework.official_driver_plugin import OfficialDriverPlugin


class DiscoveryService:
    """
    Service responsible for discovering Official Driver Plugins.
    """

    def __init__(
        self,
        loader: PluginDiscoveryLoader | None = None,
    ) -> None:
        self._loader = loader or PluginDiscoveryLoader()

    @property
    def loader(self) -> PluginDiscoveryLoader:
        """
        Returns the configured discovery loader.
        """
        return self._loader

    def discover(
        self,
        package: str,
    ) -> list[OfficialDriverPlugin]:
        """
        Discovers all Official Driver Plugins inside a package.

        Parameters
        ----------
        package
            Package to scan.

        Returns
        -------
        list[OfficialDriverPlugin]
            Discovered plugins.
        """
        return self.loader.discover(package)


__all__ = [
    "DiscoveryService",
]

