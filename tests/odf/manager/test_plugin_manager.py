"""
Tests for PluginManager.
"""

from __future__ import annotations

from official_driver_framework.manager.plugin_manager import PluginManager
from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.official_driver_plugin import OfficialDriverPlugin


class DummyPlugin(OfficialDriverPlugin):
    """Dummy plugin used for tests."""

    def _do_load(self) -> None:
        pass

    def _do_unload(self) -> None:
        pass


def create_metadata(plugin_id: str = "dummy") -> OfficialDriverMetadata:
    """Creates metadata for tests."""

    return OfficialDriverMetadata(
        plugin_id=plugin_id,
        plugin_name="Dummy Plugin",
        manufacturer="Audio Copilot",
        version="1.0.0",
        framework_version="1.0.0",
        contract_version=1,
        description="Dummy plugin",
        website="https://example.com",
        author="OpenAI",
        license="MIT",
        supported_families=("Dummy",),
        supported_models=("Dummy Model",),
        supported_protocols=("TCP",),
        default_port=1234,
        default_timeout=5.0,
        default_protocol="TCP",
        enabled=True,
        official=True,
    )


def create_plugin(plugin_id: str = "dummy") -> DummyPlugin:
    """Creates a dummy plugin."""

    return DummyPlugin(metadata=create_metadata(plugin_id))


def test_constructor() -> None:
    """Should create an empty manager."""

    manager = PluginManager()

    assert len(manager) == 0
    assert manager.plugins() == ()


def test_add_plugin() -> None:
    """Should add a plugin."""

    manager = PluginManager()
    plugin = create_plugin()

    manager.add(plugin)

    assert len(manager) == 1
    assert manager.get(plugin.plugin_id) is plugin
    assert manager.exists(plugin.plugin_id)


def test_add_replaces_existing_plugin() -> None:
    """Should replace an existing plugin with the same id."""

    manager = PluginManager()

    first = create_plugin("plugin")
    second = create_plugin("plugin")

    manager.add(first)
    manager.add(second)

    assert len(manager) == 1
    assert manager.get("plugin") is second


def test_remove_existing_plugin() -> None:
    """Should remove an existing plugin."""

    manager = PluginManager()
    plugin = create_plugin()

    manager.add(plugin)

    removed = manager.remove(plugin.plugin_id)

    assert removed is plugin
    assert len(manager) == 0
    assert not manager.exists(plugin.plugin_id)


def test_remove_unknown_plugin() -> None:
    """Should return None when removing an unknown plugin."""

    manager = PluginManager()

    assert manager.remove("unknown") is None


def test_clear() -> None:
    """Should remove all plugins."""

    manager = PluginManager()

    manager.add(create_plugin("a"))
    manager.add(create_plugin("b"))

    manager.clear()

    assert len(manager) == 0
    assert manager.plugins() == ()


def test_plugins_returns_tuple() -> None:
    """Should return all plugins."""

    manager = PluginManager()

    first = create_plugin("a")
    second = create_plugin("b")

    manager.add(first)
    manager.add(second)

    plugins = manager.plugins()

    assert plugins == (first, second)


def test_load_all() -> None:
    """Should load all plugins."""

    manager = PluginManager()

    plugin = create_plugin()

    manager.add(plugin)

    manager.load_all()

    assert plugin.loaded


def test_start_all() -> None:
    """Should start all plugins."""

    manager = PluginManager()

    plugin = create_plugin()

    manager.add(plugin)

    manager.load_all()
    manager.start_all()

    assert plugin.started


def test_stop_all() -> None:
    """Should stop all plugins."""

    manager = PluginManager()

    plugin = create_plugin()

    manager.add(plugin)

    manager.load_all()
    manager.start_all()
    manager.stop_all()

    assert not plugin.started


def test_unload_all() -> None:
    """Should unload all plugins."""

    manager = PluginManager()

    plugin = create_plugin()

    manager.add(plugin)

    manager.load_all()
    manager.unload_all()

    assert not plugin.loaded


def test_iter() -> None:
    """Should iterate over plugins."""

    manager = PluginManager()

    first = create_plugin("a")
    second = create_plugin("b")

    manager.add(first)
    manager.add(second)

    assert list(manager) == [first, second]


def test_len() -> None:
    """Should return the number of plugins."""

    manager = PluginManager()

    manager.add(create_plugin("a"))
    manager.add(create_plugin("b"))

    assert len(manager) == 2

