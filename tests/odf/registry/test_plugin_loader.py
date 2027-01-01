"""
Audio Copilot

Official Driver Framework

Tests for Plugin Loader.
"""

from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
)
from official_driver_framework.registry.plugin_loader import (
    PluginLoader,
)
from official_driver_framework.registry.plugin_registry import (
    PluginRegistry,
)


TEST_METADATA = OfficialDriverMetadata(
    plugin_id="test",
    plugin_name="Test Plugin",
    manufacturer="Audio Copilot",
)


class DummyPlugin(OfficialDriverPlugin):
    """
    Plugin concreto utilizado apenas durante os testes.
    """

    def __init__(self) -> None:
        super().__init__(metadata=TEST_METADATA)

    def _do_load(self) -> None:
        pass

    def _do_unload(self) -> None:
        pass


def create_plugin() -> OfficialDriverPlugin:
    """
    Factory utilizada pelo PluginLoader.
    """
    return DummyPlugin()


def test_default_values() -> None:
    """
    Deve criar o loader corretamente.
    """
    registry = PluginRegistry()

    loader = PluginLoader(
        registry=registry,
        plugin_factory=create_plugin,
    )

    assert loader.registry is registry


def test_load_plugin() -> None:
    """
    Deve instanciar, carregar e registrar um plugin.
    """
    registry = PluginRegistry()

    loader = PluginLoader(
        registry=registry,
        plugin_factory=create_plugin,
    )

    plugin = loader.load()

    assert isinstance(plugin, DummyPlugin)
    assert plugin.loaded is True

    assert registry.count == 1
    assert registry.exists(plugin.plugin_id)
    assert registry.get(plugin.plugin_id) is plugin


def test_unload_plugin() -> None:
    """
    Deve descarregar e remover um plugin.
    """
    registry = PluginRegistry()

    loader = PluginLoader(
        registry=registry,
        plugin_factory=create_plugin,
    )

    plugin = loader.load()

    loader.unload(plugin)

    assert plugin.loaded is False
    assert registry.count == 0
    assert not registry.exists(plugin.plugin_id)


def test_reload_plugin() -> None:
    """
    Deve recriar um plugin.
    """
    registry = PluginRegistry()

    loader = PluginLoader(
        registry=registry,
        plugin_factory=create_plugin,
    )

    first = loader.load()
    second = loader.reload(first)

    assert first is not second
    assert first.loaded is False
    assert second.loaded is True

    assert registry.count == 1
    assert registry.get(second.plugin_id) is second


def test_is_loaded() -> None:
    """
    Deve informar se um plugin está carregado.
    """
    registry = PluginRegistry()

    loader = PluginLoader(
        registry=registry,
        plugin_factory=create_plugin,
    )

    plugin = loader.load()

    assert loader.is_loaded(plugin) is True

    loader.unload(plugin)

    assert loader.is_loaded(plugin) is False


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """
    registry = PluginRegistry()

    loader = PluginLoader(
        registry=registry,
        plugin_factory=create_plugin,
    )

    assert "PluginLoader" in repr(loader)

