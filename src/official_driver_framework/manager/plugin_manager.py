"""
Audio Copilot

Official Driver Framework

Plugin Manager.
"""

from __future__ import annotations

from official_driver_framework.official_driver_plugin import OfficialDriverPlugin


class PluginManager:
    """
    Manages the lifecycle of Official Driver Plugins.
    """

    def __init__(self) -> None:
        self._plugins: dict[str, OfficialDriverPlugin] = {}

    # ------------------------------------------------------------------
    # Registration
    # ------------------------------------------------------------------

    def add(self, plugin: OfficialDriverPlugin) -> None:
        """
        Adds a plugin to the manager.

        If another plugin with the same plugin_id already exists,
        it will be replaced.
        """
        self._plugins[plugin.plugin_id] = plugin

    def remove(self, plugin_id: str) -> OfficialDriverPlugin | None:
        """
        Removes a plugin from the manager.
        """
        return self._plugins.pop(plugin_id, None)

    def clear(self) -> None:
        """
        Removes all plugins.
        """
        self._plugins.clear()

    # ------------------------------------------------------------------
    # Query
    # ------------------------------------------------------------------

    def get(self, plugin_id: str) -> OfficialDriverPlugin | None:
        """
        Returns a plugin by its identifier.
        """
        return self._plugins.get(plugin_id)

    def exists(self, plugin_id: str) -> bool:
        """
        Returns whether a plugin exists.
        """
        return plugin_id in self._plugins

    def plugins(self) -> tuple[OfficialDriverPlugin, ...]:
        """
        Returns all managed plugins.
        """
        return tuple(self._plugins.values())

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def load_all(self) -> None:
        """
        Loads all plugins.
        """
        for plugin in self._plugins.values():
            plugin.load()

    def unload_all(self) -> None:
        """
        Unloads all plugins.
        """
        for plugin in self._plugins.values():
            plugin.unload()

    def start_all(self) -> None:
        """
        Starts all plugins.
        """
        for plugin in self._plugins.values():
            plugin.start()

    def stop_all(self) -> None:
        """
        Stops all plugins.
        """
        for plugin in self._plugins.values():
            plugin.stop()

    # ------------------------------------------------------------------
    # Misc
    # ------------------------------------------------------------------

    def __len__(self) -> int:
        return len(self._plugins)

    def __iter__(self):
        return iter(self._plugins.values())


__all__ = [
    "PluginManager",
]

