"""
Audio Copilot

Official Driver Framework

Discovery Framework.
"""

from __future__ import annotations

from official_driver_framework.discovery.discovery_service import DiscoveryService
from official_driver_framework.discovery.plugin_discovery_loader import (
    PluginDiscoveryLoader,
)
from official_driver_framework.official_driver_plugin import OfficialDriverPlugin


class DiscoveryFramework:
    """
    High-level interface for plugin discovery.

    This class provides a facade over the discovery subsystem.
    """

    def __init__(
        self,
        service: DiscoveryService | None = None,
    ) -> None:
        self._service = service or DiscoveryService()

    @property
    def service(self) -> DiscoveryService:
        """
        Returns the configured discovery service.
        """
        return self._service

    @classmethod
    def from_loader(
        cls,
        loader: PluginDiscoveryLoader,
    ) -> "DiscoveryFramework":
        """
        Creates a DiscoveryFramework using a specific loader.
        """
        service = DiscoveryService(loader)
        return cls(service)

    def discover(
        self,
        package: str,
    ) -> list[OfficialDriverPlugin]:
        """
        Discovers all Official Driver Plugins in a package.

        Parameters
        ----------
        package
            Package to scan.

        Returns
        -------
        list[OfficialDriverPlugin]
            Discovered plugins.
        """
        return self.service.discover(package)


__all__ = [
    "DiscoveryFramework",
]

