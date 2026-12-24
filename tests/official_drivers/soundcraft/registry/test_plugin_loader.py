"""
Tests for Plugin Loader.

Audio Copilot
"""

from src.official_drivers.soundcraft.plugin import SoundcraftPlugin
from src.official_drivers.soundcraft.registry.plugin_loader import (
    PluginLoader,
)
from src.official_drivers.soundcraft.registry.plugin_registry import (
    PluginRegistry,
)


def test_loader_stores_registry() -> None:
    registry = PluginRegistry()

    loader = PluginLoader(registry)

    assert loader.registry is registry


def test_load_returns_soundcraft_plugin() -> None:
    registry = PluginRegistry()
    loader = PluginLoader(registry)

    plugin = loader.load()

    assert isinstance(plugin, SoundcraftPlugin)


def test_load_registers_plugin() -> None:
    registry = PluginRegistry()
    loader = PluginLoader(registry)

    plugin = loader.load()

    assert registry.count() == 1
    assert registry.get(plugin.plugin_id) is plugin


def test_unload_removes_plugin() -> None:
    registry = PluginRegistry()
    loader = PluginLoader(registry)

    plugin = loader.load()

    loader.unload(plugin.plugin_id)

    assert registry.count() == 0
    assert registry.get(plugin.plugin_id) is None


def test_unload_unknown_plugin_does_not_raise() -> None:
    registry = PluginRegistry()
    loader = PluginLoader(registry)

    loader.unload("unknown")

    assert registry.count() == 0


def test_reload_returns_new_plugin_instance() -> None:
    registry = PluginRegistry()
    loader = PluginLoader(registry)

    first = loader.load()
    second = loader.reload()

    assert isinstance(second, SoundcraftPlugin)
    assert second is not first


def test_reload_clears_previous_registry() -> None:
    registry = PluginRegistry()
    loader = PluginLoader(registry)

    first = loader.load()

    second = loader.reload()

    assert registry.count() == 1
    assert registry.get(second.plugin_id) is second
    assert registry.get(first.plugin_id) is second


def test_reload_keeps_plugin_registered() -> None:
    registry = PluginRegistry()
    loader = PluginLoader(registry)

    plugin = loader.reload()

    assert registry.exists(plugin.plugin_id)
    assert registry.get(plugin.plugin_id) is plugin


def test_multiple_loads_keep_single_registered_plugin() -> None:
    registry = PluginRegistry()
    loader = PluginLoader(registry)

    loader.load()
    loader.load()

    assert registry.count() == 1


def test_load_plugin_has_expected_id() -> None:
    registry = PluginRegistry()
    loader = PluginLoader(registry)

    plugin = loader.load()

    assert plugin.plugin_id == "soundcraft"


def test_load_plugin_has_expected_manufacturer() -> None:
    registry = PluginRegistry()
    loader = PluginLoader(registry)

    plugin = loader.load()

    assert plugin.manufacturer == "Soundcraft"


def test_registry_reference_remains_same() -> None:
    registry = PluginRegistry()

    loader = PluginLoader(registry)

    loader.load()

    assert loader.registry is registry