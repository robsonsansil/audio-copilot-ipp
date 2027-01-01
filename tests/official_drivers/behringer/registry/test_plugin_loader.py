"""
Tests for Behringer Plugin Loader.
"""

from src.official_drivers.behringer.plugin import (
    BEHRINGER_PLUGIN,
)
from src.official_drivers.behringer.registry.plugin_loader import (
    BehringerPluginLoader,
)
from src.official_drivers.behringer.registry.plugin_registry import (
    BehringerPluginRegistry,
)


def create_loader():
    """Cria um loader com registro limpo."""

    registry = BehringerPluginRegistry()
    loader = BehringerPluginLoader(registry)

    return loader, registry


def test_loader_instance():
    """Loader deve ser criado corretamente."""

    loader, _ = create_loader()

    assert isinstance(loader, BehringerPluginLoader)


def test_registry_property():
    """Valida a propriedade registry."""

    loader, registry = create_loader()

    assert loader.registry is registry


def test_registry_starts_empty():
    """Registro inicia vazio."""

    _, registry = create_loader()

    assert registry.count() == 0


def test_load_registers_plugin():
    """load() registra o plugin."""

    loader, registry = create_loader()

    plugin = loader.load()

    assert plugin is BEHRINGER_PLUGIN
    assert registry.count() == 1
    assert registry.get("behringer") is BEHRINGER_PLUGIN


def test_load_returns_plugin():
    """load() retorna o plugin oficial."""

    loader, _ = create_loader()

    plugin = loader.load()

    assert plugin is BEHRINGER_PLUGIN


def test_unload_removes_plugin():
    """unload() remove o plugin."""

    loader, registry = create_loader()

    loader.load()

    loader.unload()

    assert registry.count() == 0
    assert registry.get("behringer") is None


def test_unload_when_empty():
    """unload() em registro vazio não gera erro."""

    loader, registry = create_loader()

    loader.unload()

    assert registry.count() == 0


def test_reload_keeps_single_plugin():
    """reload() mantém apenas uma instância registrada."""

    loader, registry = create_loader()

    loader.load()
    plugin = loader.reload()

    assert plugin is BEHRINGER_PLUGIN
    assert registry.count() == 1
    assert registry.get("behringer") is BEHRINGER_PLUGIN


def test_reload_returns_plugin():
    """reload() retorna o plugin oficial."""

    loader, _ = create_loader()

    plugin = loader.reload()

    assert plugin is BEHRINGER_PLUGIN


def test_multiple_loads_keep_single_registry_entry():
    """Múltiplos load() não duplicam registros."""

    loader, registry = create_loader()

    loader.load()
    loader.load()

    assert registry.count() == 1
    assert registry.get("behringer") is BEHRINGER_PLUGIN
