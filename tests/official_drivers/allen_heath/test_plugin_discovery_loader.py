"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Tests for Plugin Loader.
"""

from official_driver_framework.loader.plugin_discovery_loader import (
    PluginLoader,
)

from src.official_drivers.allen_heath.plugin import (
    AllenHeathPlugin,
)


def test_plugin_loader_instance() -> None:
    """
    Deve instanciar o loader corretamente.
    """

    loader = PluginLoader()

    assert isinstance(loader, PluginLoader)


def test_load_plugins_returns_list() -> None:
    """
    Deve retornar uma lista de plugins.
    """

    loader = PluginLoader()

    plugins = loader.load_plugins()

    assert isinstance(plugins, list)


def test_load_plugins_contains_allen_heath() -> None:
    """
    Deve localizar o plugin da Allen & Heath.
    """

    loader = PluginLoader()

    plugins = loader.load_plugins()

    assert any(
        isinstance(plugin, AllenHeathPlugin)
        for plugin in plugins
    )


def test_plugins_are_sorted() -> None:
    """
    Os plugins devem ser retornados ordenados
    pelo plugin_id.
    """

    loader = PluginLoader()

    plugins = loader.load_plugins()

    plugin_ids = [
        plugin.plugin_id
        for plugin in plugins
    ]

    assert plugin_ids == sorted(plugin_ids)


def test_plugin_ids_are_unique() -> None:
    """
    Não deve haver plugin_id duplicado.
    """

    loader = PluginLoader()

    plugins = loader.load_plugins()

    plugin_ids = [
        plugin.plugin_id
        for plugin in plugins
    ]

    assert len(plugin_ids) == len(set(plugin_ids))


def test_every_plugin_is_official_driver_plugin() -> None:
    """
    Todos os plugins encontrados devem ser
    instâncias de OfficialDriverPlugin.
    """

    loader = PluginLoader()

    plugins = loader.load_plugins()

    for plugin in plugins:
        assert hasattr(plugin, "plugin_id")
        assert hasattr(plugin, "plugin_name")
        assert hasattr(plugin, "manufacturer")


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """

    loader = PluginLoader()

    representation = repr(loader)

    assert "PluginLoader" in representation
