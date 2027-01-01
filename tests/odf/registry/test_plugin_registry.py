"""
Audio Copilot

Official Driver Framework

Tests for Plugin Registry.
"""

from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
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
    Plugin concreto utilizado apenas nos testes.
    """

    def __init__(self) -> None:
        super().__init__(metadata=TEST_METADATA)

    def _do_load(self) -> None:
        pass

    def _do_unload(self) -> None:
        pass


def test_default_values() -> None:
    """
    Deve criar um registro vazio.
    """
    registry = PluginRegistry()

    assert registry.count == 0
    assert registry.plugins == {}


def test_register_plugin() -> None:
    """
    Deve registrar um plugin.
    """
    registry = PluginRegistry()
    plugin = DummyPlugin()

    registry.register(plugin)

    assert registry.count == 1
    assert registry.contains(plugin.plugin_id)
    assert registry.exists(plugin.plugin_id)
    assert registry.get(plugin.plugin_id) is plugin


def test_unregister_plugin() -> None:
    """
    Deve remover um plugin registrado.
    """
    registry = PluginRegistry()
    plugin = DummyPlugin()

    registry.register(plugin)
    registry.unregister(plugin.plugin_id)

    assert registry.count == 0
    assert registry.contains(plugin.plugin_id) is False
    assert registry.exists(plugin.plugin_id) is False
    assert registry.get(plugin.plugin_id) is None


def test_unregister_unknown_plugin() -> None:
    """
    Remover um plugin inexistente não deve gerar erro.
    """
    registry = PluginRegistry()

    registry.unregister("unknown")

    assert registry.count == 0


def test_get_unknown_plugin() -> None:
    """
    Deve retornar None para plugins inexistentes.
    """
    registry = PluginRegistry()

    assert registry.get("unknown") is None


def test_contains() -> None:
    """
    Deve informar corretamente se um plugin está registrado.
    """
    registry = PluginRegistry()
    plugin = DummyPlugin()

    assert registry.contains(plugin.plugin_id) is False

    registry.register(plugin)

    assert registry.contains(plugin.plugin_id) is True


def test_exists() -> None:
    """
    O alias exists() deve produzir o mesmo resultado de contains().
    """
    registry = PluginRegistry()
    plugin = DummyPlugin()

    assert registry.exists(plugin.plugin_id) is False

    registry.register(plugin)

    assert registry.exists(plugin.plugin_id) is True


def test_clear() -> None:
    """
    Deve remover todos os plugins registrados.
    """
    registry = PluginRegistry()

    registry.register(DummyPlugin())

    assert registry.count == 1

    registry.clear()

    assert registry.count == 0
    assert registry.plugins == {}


def test_plugin_ids() -> None:
    """
    Deve retornar os identificadores registrados.
    """
    registry = PluginRegistry()
    plugin = DummyPlugin()

    registry.register(plugin)

    assert registry.plugin_ids() == (plugin.plugin_id,)


def test_all() -> None:
    """
    Deve retornar todos os plugins registrados.
    """
    registry = PluginRegistry()
    plugin = DummyPlugin()

    registry.register(plugin)

    assert registry.all() == (plugin,)


def test_len() -> None:
    """
    __len__ deve refletir a quantidade de plugins.
    """
    registry = PluginRegistry()

    assert len(registry) == 0

    registry.register(DummyPlugin())

    assert len(registry) == 1


def test_contains_operator() -> None:
    """
    O operador in deve funcionar corretamente.
    """
    registry = PluginRegistry()
    plugin = DummyPlugin()

    registry.register(plugin)

    assert plugin.plugin_id in registry
    assert "unknown" not in registry


def test_repr_contains_main_information() -> None:
    """
    O __repr__ deve conter as principais informações.
    """
    registry = PluginRegistry()

    representation = repr(registry)

    assert "PluginRegistry" in representation
    assert "count=0" in representation

