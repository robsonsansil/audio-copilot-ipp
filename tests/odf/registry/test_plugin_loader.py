"""
Testes do PluginLoader.
"""

from official_driver_framework.registry.plugin_loader import (
    PluginLoader,
)
from official_driver_framework.registry.plugin_registry import (
    PluginRegistry,
)

from src.official_drivers.soundcraft.plugin_contract import (
    SoundcraftPlugin,
)


def plugin_factory() -> SoundcraftPlugin:
    """
    Factory utilizada pelos testes.
    """
    return SoundcraftPlugin()


def test_loader_stores_registry() -> None:
    registry = PluginRegistry()

    loader = PluginLoader(
        registry=registry,
        plugin_factory=plugin_factory,
    )

    assert loader.registry is registry


def test_load_returns_soundcraft_plugin() -> None:
    registry = PluginRegistry()

    loader = PluginLoader(
        registry=registry,
        plugin_factory=plugin_factory,
    )

    plugin = loader.load()

    assert isinstance(plugin, SoundcraftPlugin)


def test_load_registers_plugin() -> None:
    registry = PluginRegistry()

    loader = PluginLoader(
        registry=registry,
        plugin_factory=plugin_factory,
    )

    plugin = loader.load()

    assert registry.exists(plugin.plugin_id)


def test_unload_unregisters_plugin() -> None:
    registry = PluginRegistry()

    loader = PluginLoader(
        registry=registry,
        plugin_factory=plugin_factory,
    )

    plugin = loader.load()

    assert registry.exists(plugin.plugin_id)

    loader.unload(plugin.plugin_id)

    assert not registry.exists(plugin.plugin_id)


def test_reload_recreates_plugin() -> None:
    registry = PluginRegistry()

    loader = PluginLoader(
        registry=registry,
        plugin_factory=plugin_factory,
    )

    first = loader.load()
    second = loader.reload()

    assert isinstance(second, SoundcraftPlugin)
    assert registry.count() == 1
    assert registry.exists(second.plugin_id)
    assert first is not second
