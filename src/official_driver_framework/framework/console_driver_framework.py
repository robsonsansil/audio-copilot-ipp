"""
Audio Copilot

Official Driver Framework

Console Driver Framework.
"""

from __future__ import annotations

from official_driver_framework.framework.discovery_framework import (
    DiscoveryFramework,
)
from official_driver_framework.manager.plugin_manager import PluginManager
from official_driver_framework.official_driver_plugin import OfficialDriverPlugin


class ConsoleDriverFramework:
    """
    High-level facade for the Official Driver Framework.

    This class coordinates plugin discovery and lifecycle management.
    """

    def __init__(
        self,
        *,
        discovery: DiscoveryFramework | None = None,
        manager: PluginManager | None = None,
    ) -> None:
        self._discovery = discovery or DiscoveryFramework()
        self._manager = manager or PluginManager()

    # ------------------------------------------------------------------
    # Properties
    # ------------------------------------------------------------------

    @property
    def discovery(self) -> DiscoveryFramework:
        """
        Returns the discovery framework.
        """
        return self._discovery

    @property
    def manager(self) -> PluginManager:
        """
        Returns the plugin manager.
        """
        return self._manager

    # ------------------------------------------------------------------
    # Discovery
    # ------------------------------------------------------------------

    def discover(
        self,
        package: str,
    ) -> list[OfficialDriverPlugin]:
        """
        Discovers plugins from a package.
        """
        return self.discovery.discover(package)

    # ------------------------------------------------------------------
    # Registration
    # ------------------------------------------------------------------

    def register(
        self,
        plugin: OfficialDriverPlugin,
    ) -> None:
        """
        Registers a plugin.
        """
        self.manager.add(plugin)

    def unregister(
        self,
        plugin_id: str,
    ) -> OfficialDriverPlugin | None:
        """
        Unregisters a plugin.
        """
        return self.manager.remove(plugin_id)

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def load_all(self) -> None:
        """
        Loads all registered plugins.
        """
        self.manager.load_all()

    def start_all(self) -> None:
        """
        Starts all registered plugins.
        """
        self.manager.start_all()

    def stop_all(self) -> None:
        """
        Stops all registered plugins.
        """
        self.manager.stop_all()

    def unload_all(self) -> None:
        """
        Unloads all registered plugins.
        """
        self.manager.unload_all()


__all__ = [
    "ConsoleDriverFramework",
]

