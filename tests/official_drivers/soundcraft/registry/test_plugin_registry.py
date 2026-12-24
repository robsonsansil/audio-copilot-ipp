"""
Tests for Plugin Registry.

Audio Copilot
"""

from src.official_drivers.soundcraft.plugin import SoundcraftPlugin
from src.official_drivers.soundcraft.registry.plugin_registry import (
    PluginRegistry,
)


def test_registry_starts_empty() -> None:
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


def test_unregister_unknown_plugin_does_not_raise() -> None:
    registry = PluginRegistry()

    registry.unregister("unknown")

    assert registry.count() == 0


def test_get_unknown_plugin_returns_none() -> None:
    registry = PluginRegistry()

    assert registry.get("unknown") is None


def test_exists_returns_false_for_unknown_plugin() -> None:
    registry = PluginRegistry()

    assert not registry.exists("soundcraft")


def test_clear_registry() -> None:
    registry = PluginRegistry()

    registry.register(SoundcraftPlugin())

    registry.clear()

    assert registry.count() == 0
    assert registry.all() == ()


def test_all_returns_registered_plugins() -> None:
    registry = PluginRegistry()

    plugin = SoundcraftPlugin()

    registry.register(plugin)

    plugins = registry.all()

    assert len(plugins) == 1
    assert plugins[0] is plugin


def test_plugin_ids_returns_registered_ids() -> None:
    registry = PluginRegistry()

    plugin = SoundcraftPlugin()

    registry.register(plugin)

    assert registry.plugin_ids() == ("soundcraft",)


def test_len_returns_plugin_count() -> None:
    registry = PluginRegistry()

    assert len(registry) == 0

    registry.register(SoundcraftPlugin())

    assert len(registry) == 1


def test_contains_returns_true_when_registered() -> None:
    registry = PluginRegistry()

    registry.register(SoundcraftPlugin())

    assert "soundcraft" in registry


def test_contains_returns_false_when_not_registered() -> None:
    registry = PluginRegistry()

    assert "soundcraft" not in registry


def test_register_same_plugin_overwrites_previous_instance() -> None:
    registry = PluginRegistry()

    plugin1 = SoundcraftPlugin()
    plugin2 = SoundcraftPlugin()

    registry.register(plugin1)
    registry.register(plugin2)

    assert registry.count() == 1
    assert registry.get("soundcraft") is plugin2