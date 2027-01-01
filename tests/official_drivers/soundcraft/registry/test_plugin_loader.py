"""
Audio Copilot

Official Driver Plugin
Soundcraft

Tests for Plugin Loader.
"""

from official_driver_framework.registry.plugin_registry import (
    PluginRegistry,
)

from src.official_drivers.soundcraft.plugin import (
    SoundcraftPlugin,
)
from src.official_drivers.soundcraft.registry.plugin_loader import (
    SoundcraftPluginLoader,
)


def test_default_values() -> None:
    """
    Deve criar o loader corretamente.
    """

    loader = SoundcraftPluginLoader()

    assert isinstance(loader.registry, PluginRegistry)


def test_load_plugin() -> None:
    """
    Deve criar, carregar e registrar o plugin.
    """

    loader = SoundcraftPluginLoader()

    plugin = loader.load()

    assert isinstance(plugin, SoundcraftPlugin)
    assert plugin.loaded is True

    assert loader.registry.count == 1
    assert loader.registry.exists(plugin.plugin_id)
    assert loader.registry.get(plugin.plugin_id) is plugin


def test_unload_plugin() -> None:
    """
    Deve descarregar e remover o plugin.
    """

    loader = SoundcraftPluginLoader()

    plugin = loader.load()

    loader.unload(plugin)

    assert plugin.loaded is False
    assert loader.registry.count == 0
    assert not loader.registry.exists(plugin.plugin_id)


def test_reload_plugin() -> None:
    """
    Deve recriar o plugin.
    """

    loader = SoundcraftPluginLoader()

    first = loader.load()
    second = loader.reload(first)

    assert first is not second
    assert first.loaded is False
    assert second.loaded is True

    assert loader.registry.count == 1
    assert loader.registry.get(second.plugin_id) is second


def test_is_loaded() -> None:
    """
    Deve informar corretamente se o plugin está carregado.
    """

    loader = SoundcraftPluginLoader()

    plugin = loader.load()

    assert loader.is_loaded(plugin)

    loader.unload(plugin)

    assert not loader.is_loaded(plugin)


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """

    loader = SoundcraftPluginLoader()

    representation = repr(loader)

    assert "SoundcraftPluginLoader" in representation

