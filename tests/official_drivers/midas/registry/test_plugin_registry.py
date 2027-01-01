"""
Audio Copilot

Official Driver Plugin
Midas

Tests for plugin registry.
"""

from src.official_drivers.midas.plugin import (
    MidasPlugin,
)
from src.official_drivers.midas.registry.plugin_registry import (
    MidasPluginRegistry,
)


def test_default_values() -> None:
    """
    Deve criar um registro vazio.
    """

    registry = MidasPluginRegistry()

    assert registry.plugins == {}
    assert registry.count == 0


def test_register_plugin() -> None:
    """
    Deve registrar um plugin.
    """

    registry = MidasPluginRegistry()
    plugin = MidasPlugin()

    registry.register(plugin)

    assert registry.count == 1
    assert registry.contains(plugin.name)
    assert registry.get(plugin.name) is plugin


def test_unregister_plugin() -> None:
    """
    Deve remover um plugin registrado.
    """

    registry = MidasPluginRegistry()
    plugin = MidasPlugin()

    registry.register(plugin)
    registry.unregister(plugin.name)

    assert registry.count == 0
    assert registry.contains(plugin.name) is False
    assert registry.get(plugin.name) is None


def test_unregister_unknown_plugin() -> None:
    """
    Remover um plugin inexistente não deve gerar erro.
    """

    registry = MidasPluginRegistry()

    registry.unregister("Unknown Plugin")

    assert registry.count == 0


def test_get_unknown_plugin() -> None:
    """
    Deve retornar None para plugins inexistentes.
    """

    registry = MidasPluginRegistry()

    assert registry.get("Unknown Plugin") is None


def test_contains() -> None:
    """
    Deve informar corretamente se um plugin está registrado.
    """

    registry = MidasPluginRegistry()
    plugin = MidasPlugin()

    assert registry.contains(plugin.name) is False

    registry.register(plugin)

    assert registry.contains(plugin.name) is True


def test_clear() -> None:
    """
    Deve remover todos os plugins registrados.
    """

    registry = MidasPluginRegistry()

    registry.register(MidasPlugin())

    assert registry.count == 1

    registry.clear()

    assert registry.count == 0
    assert registry.plugins == {}


def test_repr_contains_main_information() -> None:
    """
    O __repr__ deve conter as principais informações.
    """

    registry = MidasPluginRegistry()

    representation = repr(registry)

    assert "MidasPluginRegistry" in representation
    assert "count=0" in representation
