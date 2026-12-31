"""
Audio Copilot

Official Driver Framework

Unit tests for PluginLoader.
"""

from official_driver_framework.loader.plugin_discovery_loader import (
    PluginLoader,
)
from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
)


def create_loader() -> PluginLoader:
    """
    Create a PluginLoader instance.
    """
    return PluginLoader()


def test_should_create_plugin_loader() -> None:
    """
    Verify that a PluginLoader instance can be created.
    """
    loader = create_loader()

    assert isinstance(loader, PluginLoader)


def test_should_return_plugin_list() -> None:
    """
    Verify that load_plugins() returns a list.
    """
    loader = create_loader()

    plugins = loader.load_plugins()

    assert isinstance(plugins, list)


def test_should_return_only_official_driver_plugins() -> None:
    """
    Verify that every returned object is an
    OfficialDriverPlugin instance.
    """
    loader = create_loader()

    plugins = loader.load_plugins()

    assert all(
        isinstance(plugin, OfficialDriverPlugin)
        for plugin in plugins
    )


def test_should_load_at_least_one_plugin() -> None:
    """
    Verify that at least one plugin is discovered.
    """
    loader = create_loader()

    plugins = loader.load_plugins()

    assert len(plugins) > 0


def test_should_not_return_duplicate_plugin_ids() -> None:
    """
    Verify that plugin identifiers are unique.
    """
    loader = create_loader()

    plugins = loader.load_plugins()

    plugin_ids = [
        plugin.plugin_id
        for plugin in plugins
    ]

    assert len(plugin_ids) == len(set(plugin_ids))


def test_should_not_return_duplicate_instances() -> None:
    """
    Verify that every plugin instance is unique.
    """
    loader = create_loader()

    plugins = loader.load_plugins()

    assert len(plugins) == len(
        {
            id(plugin)
            for plugin in plugins
        }
    )


def test_should_return_plugins_sorted_by_identifier() -> None:
    """
    Verify that plugins are returned sorted by
    plugin_id.
    """
    loader = create_loader()

    plugins = loader.load_plugins()

    plugin_ids = [
        plugin.plugin_id
        for plugin in plugins
    ]

    assert plugin_ids == sorted(plugin_ids)


def test_should_return_only_enabled_plugins() -> None:
    """
    Verify that every discovered plugin is enabled.
    """
    loader = create_loader()

    plugins = loader.load_plugins()

    assert all(
        plugin.enabled
        for plugin in plugins
    )


def test_should_return_only_official_plugins() -> None:
    """
    Verify that every discovered plugin is marked
    as official.
    """
    loader = create_loader()

    plugins = loader.load_plugins()

    assert all(
        plugin.official
        for plugin in plugins
    )


def test_should_instantiate_plugins() -> None:
    """
    Verify that all returned plugins are already
    instantiated.
    """
    loader = create_loader()

    plugins = loader.load_plugins()

    assert all(
        not isinstance(plugin, type)
        for plugin in plugins
    )
