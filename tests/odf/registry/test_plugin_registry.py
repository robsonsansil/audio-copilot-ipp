"""
Testes do PluginRegistry.
"""

from official_driver_framework.registry import PluginRegistry

from src.official_drivers.soundcraft.plugin_contract import (
    SoundcraftPlugin,
)


def test_registry_is_empty() -> None:
    registry = PluginRegistry()

    assert registry.count() == 0
    assert len(registry) == 0
    assert registry.all() == ()
    assert registry.plugin_ids() == ()


def test_register_plugin() -> None:
    registry = PluginRegistry()
    plugin = SoundcraftPlugin()

    registry.register(plugin)

    assert registry.count() == 1
    assert registry.exists(plugin.plugin_id)
    assert registry.get(plugin.plugin_id) is plugin


def test_unregister_plugin() -> None:
    registry = PluginRegistry()
    plugin = SoundcraftPlugin()

    registry.register(plugin)
    registry.unregister(plugin.plugin_id)

    assert registry.count() == 0
    assert registry.get(plugin.plugin_id) is None
    assert not registry.exists(plugin.plugin_id)


def test_clear_registry() -> None:
    registry = PluginRegistry()

    registry.register(SoundcraftPlugin())
    registry.clear()

    assert registry.count() == 0
    assert registry.all() == ()


def test_all_returns_plugins() -> None:
    registry = PluginRegistry()
    plugin = SoundcraftPlugin()

    registry.register(plugin)

    assert registry.all() == (plugin,)


def test_plugin_ids() -> None:
    registry = PluginRegistry()
    plugin = SoundcraftPlugin()

    registry.register(plugin)

    assert registry.plugin_ids() == (plugin.plugin_id,)


def test_contains() -> None:
    registry = PluginRegistry()
    plugin = SoundcraftPlugin()

    registry.register(plugin)

    assert plugin.plugin_id in registry


def test_get_unknown_plugin_returns_none() -> None:
    registry = PluginRegistry()

    assert registry.get("unknown.plugin") is None


def test_unregister_unknown_plugin_does_not_raise() -> None:
    registry = PluginRegistry()

    registry.unregister("unknown.plugin")

    assert registry.count() == 0
