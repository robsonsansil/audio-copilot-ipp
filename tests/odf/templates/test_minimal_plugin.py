"""
Testes unitários para official_driver_framework.templates.minimal_plugin.
"""

from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.plugin_context import PluginContext
from official_driver_framework.templates.minimal_plugin import (
    MinimalDriverPlugin,
)


class DummyMinimalPlugin(MinimalDriverPlugin):
    """Implementação concreta para testes."""

    def __init__(self, **kwargs):
        self.load_calls = 0
        self.unload_calls = 0
        super().__init__(**kwargs)

    def _do_load(self) -> None:
        self.load_calls += 1

    def _do_unload(self) -> None:
        self.unload_calls += 1


def create_metadata() -> OfficialDriverMetadata:
    return OfficialDriverMetadata(
        plugin_id="dummy.minimal",
        plugin_name="Dummy Minimal Plugin",
        manufacturer="Dummy",
        supported_families=("Series",),
        supported_models=("Model",),
    )


def create_plugin() -> DummyMinimalPlugin:
    return DummyMinimalPlugin(
        metadata=create_metadata(),
    )


def test_create_plugin():
    plugin = create_plugin()

    assert plugin.metadata.plugin_id == "dummy.minimal"
    assert plugin.connection is None
    assert plugin.loaded is False


def test_default_context():
    plugin = create_plugin()

    assert isinstance(plugin.context, PluginContext)


def test_custom_context():
    context = PluginContext.default()

    plugin = DummyMinimalPlugin(
        metadata=create_metadata(),
        context=context,
    )

    assert plugin.context is context


def test_connection_is_always_none():
    plugin = create_plugin()

    assert plugin.connection is None


def test_load():
    plugin = create_plugin()

    plugin.load()

    assert plugin.loaded is True
    assert plugin.load_calls == 1


def test_load_is_idempotent():
    plugin = create_plugin()

    plugin.load()
    plugin.load()

    assert plugin.load_calls == 1
    assert plugin.loaded is True


def test_unload():
    plugin = create_plugin()

    plugin.load()
    plugin.unload()

    assert plugin.loaded is False
    assert plugin.unload_calls == 1


def test_unload_is_idempotent():
    plugin = create_plugin()

    plugin.load()
    plugin.unload()
    plugin.unload()

    assert plugin.unload_calls == 1


def test_metadata_shortcuts():
    plugin = create_plugin()

    assert plugin.manufacturer == "Dummy"
    assert plugin.plugin_id == "dummy.minimal"
    assert plugin.plugin_name == "Dummy Minimal Plugin"
    assert plugin.supported_families == ("Series",)
    assert plugin.supported_models == ("Model",)


def test_repr():
    plugin = create_plugin()

    representation = repr(plugin)

    assert "DummyMinimalPlugin" in representation
    assert "Dummy" in representation
    assert "Dummy Minimal Plugin" in representation
    assert "1.0.0" in representation

