"""
Tests for Allen & Heath Plugin Loader.
"""

from official_driver_framework.registry.plugin_registry import (
    PluginRegistry,
)

from src.official_drivers.allen_heath.plugin import (
    AllenHeathPlugin,
)
from src.official_drivers.allen_heath.registry.plugin_loader import (
    AllenHeathPluginLoader,
)


def test_default_values() -> None:
    """
    Deve criar o loader corretamente.
    """

    loader = AllenHeathPluginLoader()

    assert isinstance(loader.registry, PluginRegistry)


def test_load_plugin() -> None:
    """
    Deve criar, carregar e registrar o plugin.
    """

    loader = AllenHeathPluginLoader()

    plugin = loader.load()

    assert isinstance(plugin, AllenHeathPlugin)
    assert plugin.loaded is True

    assert loader.registry.count == 1
    assert loader.registry.exists(plugin.plugin_id)
    assert (
        loader.registry.get(plugin.plugin_id)
        is plugin
    )


def test_unload_plugin() -> None:
    """
    Deve descarregar e remover o plugin.
    """

    loader = AllenHeathPluginLoader()

    plugin = loader.load()

    loader.unload(plugin)

    assert plugin.loaded is False
    assert loader.registry.count == 0
    assert not loader.registry.exists(
        plugin.plugin_id,
    )


def test_reload_plugin() -> None:
    """
    Deve recriar o plugin.
    """

    loader = AllenHeathPluginLoader()

    first = loader.load()
    second = loader.reload(first)

    assert first is not second

    assert first.loaded is False
    assert second.loaded is True

    assert loader.registry.count == 1
    assert (
        loader.registry.get(second.plugin_id)
        is second
    )


def test_is_loaded() -> None:
    """
    Deve informar corretamente se o plugin
    está carregado.
    """

    loader = AllenHeathPluginLoader()

    plugin = loader.load()

    assert loader.is_loaded(plugin)

    loader.unload(plugin)

    assert not loader.is_loaded(plugin)


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """

    loader = AllenHeathPluginLoader()

    representation = repr(loader)

    assert "AllenHeathPluginLoader" in representation

