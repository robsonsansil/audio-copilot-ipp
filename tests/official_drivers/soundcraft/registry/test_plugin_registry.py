"""
Audio Copilot

Official Driver Plugin
Soundcraft

Tests for Plugin Registry.
"""

from official_driver_framework.registry.plugin_registry import (
    PluginRegistry,
)

from src.official_drivers.soundcraft.plugin import (
    SoundcraftPlugin,
)
from src.official_drivers.soundcraft.registry.plugin_registry import (
    SoundcraftPluginRegistry,
)


def test_default_values() -> None:
    """
    Deve criar um registro vazio.
    """

    registry = SoundcraftPluginRegistry()

    assert isinstance(registry, PluginRegistry)
    assert registry.count == 0
    assert registry.plugins == {}


def test_register_plugin() -> None:
    """
    Deve registrar um plugin.
    """

    registry = SoundcraftPluginRegistry()
    plugin = SoundcraftPlugin()

    registry.register(plugin)

    assert registry.count == 1
    assert registry.contains(plugin.plugin_id)
    assert registry.exists(plugin.plugin_id)
    assert registry.get(plugin.plugin_id) is plugin


def test_unregister_plugin() -> None:
    """
    Deve remover um plugin registrado.
    """

    registry = SoundcraftPluginRegistry()
    plugin = SoundcraftPlugin()

    registry.register(plugin)
    registry.unregister(plugin.plugin_id)

    assert registry.count == 0
    assert not registry.contains(plugin.plugin_id)
    assert not registry.exists(plugin.plugin_id)
    assert registry.get(plugin.plugin_id) is None


def test_unregister_unknown_plugin() -> None:
    """
    Remover um plugin inexistente não deve gerar erro.
    """

    registry = SoundcraftPluginRegistry()

    registry.unregister("unknown")

    assert registry.count == 0


def test_get_unknown_plugin() -> None:
    """
    Deve retornar None para plugins inexistentes.
    """

    registry = SoundcraftPluginRegistry()

    assert registry.get("unknown") is None


def test_contains() -> None:
    """
    Deve informar corretamente se um plugin está registrado.
    """

    registry = SoundcraftPluginRegistry()
    plugin = SoundcraftPlugin()

    assert registry.contains(plugin.plugin_id) is False

    registry.register(plugin)

    assert registry.contains(plugin.plugin_id) is True


def test_exists() -> None:
    """
    exists() deve produzir o mesmo resultado de contains().
    """

    registry = SoundcraftPluginRegistry()
    plugin = SoundcraftPlugin()

    assert registry.exists(plugin.plugin_id) is False

    registry.register(plugin)

    assert registry.exists(plugin.plugin_id) is True


def test_clear() -> None:
    """
    Deve remover todos os plugins registrados.
    """

    registry = SoundcraftPluginRegistry()

    registry.register(SoundcraftPlugin())

    assert registry.count == 1

    registry.clear()

    assert registry.count == 0
    assert registry.plugins == {}


def test_plugin_ids() -> None:
    """
    Deve retornar os identificadores registrados.
    """

    registry = SoundcraftPluginRegistry()
    plugin = SoundcraftPlugin()

    registry.register(plugin)

    assert registry.plugin_ids() == (plugin.plugin_id,)


def test_all() -> None:
    """
    Deve retornar todos os plugins registrados.
    """

    registry = SoundcraftPluginRegistry()
    plugin = SoundcraftPlugin()

    registry.register(plugin)

    assert registry.all() == (plugin,)


def test_len() -> None:
    """
    __len__ deve refletir a quantidade de plugins.
    """

    registry = SoundcraftPluginRegistry()

    assert len(registry) == 0

    registry.register(SoundcraftPlugin())

    assert len(registry) == 1


def test_contains_operator() -> None:
    """
    O operador in deve funcionar corretamente.
    """

    registry = SoundcraftPluginRegistry()
    plugin = SoundcraftPlugin()

    registry.register(plugin)

    assert plugin.plugin_id in registry
    assert "unknown" not in registry


def test_repr_contains_main_information() -> None:
    """
    O __repr__ deve conter as principais informações.
    """

    registry = SoundcraftPluginRegistry()

    representation = repr(registry)

    assert "SoundcraftPluginRegistry" in representation
    assert "count=0" in representation

