"""
Tests for Behringer Plugin Registry.
"""

from src.official_drivers.behringer.plugin import (
    BEHRINGER_PLUGIN,
)
from src.official_drivers.behringer.registry.plugin_registry import (
    BEHRINGER_PLUGIN_REGISTRY,
    BehringerPluginRegistry,
)


def setup_function():
    """Garante registro limpo antes de cada teste."""

    BEHRINGER_PLUGIN_REGISTRY.clear()


def teardown_function():
    """Limpa o registro após cada teste."""

    BEHRINGER_PLUGIN_REGISTRY.clear()


def test_registry_instance():
    """Registry deve ser uma instância da classe."""

    assert isinstance(
        BEHRINGER_PLUGIN_REGISTRY,
        BehringerPluginRegistry,
    )


def test_registry_starts_empty():
    """Registro deve iniciar vazio."""

    assert BEHRINGER_PLUGIN_REGISTRY.count() == 0
    assert BEHRINGER_PLUGIN_REGISTRY.all() == {}


def test_register_plugin():
    """Registra um plugin."""

    BEHRINGER_PLUGIN_REGISTRY.register(BEHRINGER_PLUGIN)

    assert BEHRINGER_PLUGIN_REGISTRY.count() == 1
    assert (
        BEHRINGER_PLUGIN_REGISTRY.get("behringer")
        is BEHRINGER_PLUGIN
    )


def test_register_same_plugin_replaces():
    """Registrar novamente substitui a entrada."""

    BEHRINGER_PLUGIN_REGISTRY.register(BEHRINGER_PLUGIN)
    BEHRINGER_PLUGIN_REGISTRY.register(BEHRINGER_PLUGIN)

    assert BEHRINGER_PLUGIN_REGISTRY.count() == 1


def test_unregister_plugin():
    """Remove um plugin."""

    BEHRINGER_PLUGIN_REGISTRY.register(BEHRINGER_PLUGIN)
    BEHRINGER_PLUGIN_REGISTRY.unregister("behringer")

    assert BEHRINGER_PLUGIN_REGISTRY.count() == 0
    assert (
        BEHRINGER_PLUGIN_REGISTRY.get("behringer")
        is None
    )


def test_unregister_unknown_plugin():
    """Remover plugin inexistente não gera erro."""

    BEHRINGER_PLUGIN_REGISTRY.unregister("unknown")

    assert BEHRINGER_PLUGIN_REGISTRY.count() == 0


def test_get_unknown_plugin():
    """Busca plugin inexistente."""

    assert (
        BEHRINGER_PLUGIN_REGISTRY.get("unknown")
        is None
    )


def test_all_returns_copy():
    """all() deve retornar uma cópia."""

    BEHRINGER_PLUGIN_REGISTRY.register(BEHRINGER_PLUGIN)

    plugins = BEHRINGER_PLUGIN_REGISTRY.all()

    plugins.clear()

    assert BEHRINGER_PLUGIN_REGISTRY.count() == 1


def test_clear_registry():
    """Limpa todos os plugins."""

    BEHRINGER_PLUGIN_REGISTRY.register(BEHRINGER_PLUGIN)

    BEHRINGER_PLUGIN_REGISTRY.clear()

    assert BEHRINGER_PLUGIN_REGISTRY.count() == 0
    assert BEHRINGER_PLUGIN_REGISTRY.all() == {}


def test_registered_plugin_metadata():
    """Plugin registrado deve manter seus metadados."""

    BEHRINGER_PLUGIN_REGISTRY.register(BEHRINGER_PLUGIN)

    plugin = BEHRINGER_PLUGIN_REGISTRY.get("behringer")

    assert plugin is not None
    assert plugin.plugin_id == "behringer"
    assert plugin.manufacturer == "Behringer"
