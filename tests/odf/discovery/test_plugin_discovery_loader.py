"""
Tests for PluginDiscoveryLoader.
"""

from __future__ import annotations

from types import ModuleType

from official_driver_framework.discovery.plugin_discovery_loader import (
    PluginDiscoveryLoader,
)
from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
)


class DummyPlugin(OfficialDriverPlugin):
    """Dummy plugin used for tests."""

    def _do_load(self) -> None:
        pass

    def _do_unload(self) -> None:
        pass


def create_metadata() -> OfficialDriverMetadata:
    """Creates metadata for tests."""

    return OfficialDriverMetadata(
        plugin_id="dummy",
        plugin_name="Dummy Plugin",
        manufacturer="Audio Copilot",
        version="1.0.0",
        framework_version="1.0.0",
        contract_version=1,
        description="Dummy plugin",
        website="https://example.com",
        author="Audio Copilot",
        license="MIT",
        supported_families=("Dummy",),
        supported_models=("Dummy",),
        supported_protocols=("TCP",),
        default_port=1000,
        default_timeout=5.0,
        default_protocol="TCP",
        enabled=True,
        official=True,
    )


def create_plugin() -> DummyPlugin:
    """Creates a dummy plugin."""

    return DummyPlugin(metadata=create_metadata())


def test_load_plugin_returns_plugin() -> None:
    """Should return the plugin instance."""

    loader = PluginDiscoveryLoader()

    module = ModuleType("dummy_module")
    module.PLUGIN = create_plugin()

    plugin = loader.load_plugin(module)

    assert isinstance(plugin, DummyPlugin)


def test_load_plugin_returns_none_when_missing() -> None:
    """Should return None when module has no PLUGIN."""

    loader = PluginDiscoveryLoader()

    module = ModuleType("dummy_module")

    assert loader.load_plugin(module) is None


def test_load_plugin_returns_none_when_invalid() -> None:
    """Should return None when PLUGIN is not an OfficialDriverPlugin."""

    loader = PluginDiscoveryLoader()

    module = ModuleType("dummy_module")
    module.PLUGIN = object()

    assert loader.load_plugin(module) is None


def test_discover_returns_plugins(monkeypatch) -> None:
    """Should discover plugins."""

    loader = PluginDiscoveryLoader()

    package = ModuleType("dummy_package")
    package.__path__ = ["dummy"]

    plugin_module = ModuleType("plugin_module")
    plugin_module.PLUGIN = create_plugin()

    monkeypatch.setattr(
        "official_driver_framework.discovery.plugin_discovery_loader.import_module",
        lambda name: package if name == "dummy.package" else plugin_module,
    )

    monkeypatch.setattr(
        "official_driver_framework.discovery.plugin_discovery_loader.iter_modules",
        lambda path: [(None, "plugin", False)],
    )

    plugins = loader.discover("dummy.package")

    assert len(plugins) == 1
    assert isinstance(plugins[0], DummyPlugin)


def test_discover_returns_empty_list(monkeypatch) -> None:
    """Should return an empty list when no plugins are found."""

    loader = PluginDiscoveryLoader()

    package = ModuleType("dummy_package")
    package.__path__ = ["dummy"]

    monkeypatch.setattr(
        "official_driver_framework.discovery.plugin_discovery_loader.import_module",
        lambda name: package,
    )

    monkeypatch.setattr(
        "official_driver_framework.discovery.plugin_discovery_loader.iter_modules",
        lambda path: [],
    )

    assert loader.discover("dummy.package") == []

