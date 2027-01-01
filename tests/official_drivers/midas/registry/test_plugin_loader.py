"""
Audio Copilot

Official Driver Plugin
Midas

Tests for plugin loader.
"""

from src.official_drivers.midas.plugin import (
    MidasPlugin,
)
from src.official_drivers.midas.registry.plugin_loader import (
    MidasPluginLoader,
)


def test_load() -> None:
    """
    Deve criar e carregar um plugin.
    """

    loader = MidasPluginLoader()

    plugin = loader.load()

    assert isinstance(plugin, MidasPlugin)
    assert plugin.is_loaded is True
    assert plugin.is_started is False


def test_unload() -> None:
    """
    Deve descarregar um plugin.
    """

    loader = MidasPluginLoader()

    plugin = loader.load()
    plugin.start()

    loader.unload(plugin)

    assert plugin.is_loaded is False
    assert plugin.is_started is False


def test_reload() -> None:
    """
    Deve descarregar o plugin atual e retornar uma nova
    instância carregada.
    """

    loader = MidasPluginLoader()

    plugin = loader.load()
    plugin.start()

    new_plugin = loader.reload(plugin)

    assert plugin.is_loaded is False
    assert plugin.is_started is False

    assert isinstance(new_plugin, MidasPlugin)
    assert new_plugin is not plugin
    assert new_plugin.is_loaded is True
    assert new_plugin.is_started is False


def test_is_loaded() -> None:
    """
    Deve informar corretamente se um plugin está carregado.
    """

    loader = MidasPluginLoader()

    plugin = MidasPlugin()

    assert loader.is_loaded(plugin) is False

    plugin.load()

    assert loader.is_loaded(plugin) is True


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """

    loader = MidasPluginLoader()

    representation = repr(loader)

    assert representation == "MidasPluginLoader()"
