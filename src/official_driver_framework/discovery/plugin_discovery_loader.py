"""
Official Driver Framework

Plugin Discovery Loader.
"""

from __future__ import annotations

from importlib import import_module
from pkgutil import iter_modules
from types import ModuleType

from official_driver_framework.official_driver_plugin import OfficialDriverPlugin


class PluginDiscoveryLoader:
    """
    Discovers Official Driver Plugins.

    This class scans Python packages, imports plugin modules and
    returns instantiated OfficialDriverPlugin objects.

    Responsibilities
    ----------------
    - Discover plugin modules.
    - Import plugin modules.
    - Instantiate OfficialDriverPlugin objects.

    Non Responsibilities
    --------------------
    - Plugin validation.
    - Plugin registration.
    - Driver creation.
    - Console discovery.
    """

    def discover(
        self,
        package: str,
    ) -> list[OfficialDriverPlugin]:
        """
        Discovers all plugins inside a package.

        Parameters
        ----------
        package
            Package containing official driver plugins.

        Returns
        -------
        list[OfficialDriverPlugin]
            Discovered plugins.
        """
        plugins: list[OfficialDriverPlugin] = []

        package_module = import_module(package)

        for _, module_name, _ in iter_modules(package_module.__path__):
            module = import_module(f"{package}.{module_name}")

            plugin = self.load_plugin(module)

            if plugin is not None:
                plugins.append(plugin)

        return plugins

    def load_plugin(
        self,
        module: ModuleType,
    ) -> OfficialDriverPlugin | None:
        """
        Loads a plugin instance from a module.

        Parameters
        ----------
        module
            Imported module.

        Returns
        -------
        OfficialDriverPlugin | None
            Plugin instance if found.
        """
        plugin = getattr(module, "PLUGIN", None)

        if plugin is None:
            return None

        if not isinstance(plugin, OfficialDriverPlugin):
            return None

        return plugin


__all__ = [
    "PluginDiscoveryLoader",
]

