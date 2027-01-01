"""
Audio Copilot

Official Driver Framework

Tests for OfficialDriverPlugin.
"""

from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
)


TEST_METADATA = OfficialDriverMetadata(
    plugin_id="test",
    plugin_name="Test Plugin",
    manufacturer="Audio Copilot",
)


class DummyPlugin(OfficialDriverPlugin):
    """
    Implementação concreta utilizada apenas
    durante os testes.
    """

    def __init__(self) -> None:
        super().__init__(metadata=TEST_METADATA)

        self.load_called = False
        self.unload_called = False

    def _do_load(self) -> None:
        self.load_called = True

    def _do_unload(self) -> None:
        self.unload_called = True


def test_default_values() -> None:
    """
    Deve criar um plugin com os valores padrão.
    """

    plugin = DummyPlugin()

    assert plugin.metadata is TEST_METADATA
    assert plugin.plugin_id == "test"
    assert plugin.plugin_name == "Test Plugin"
    assert plugin.name == "Test Plugin"
    assert plugin.manufacturer == "Audio Copilot"
    assert plugin.loaded is False
    assert plugin.enabled is True
    assert plugin.official is True


def test_load() -> None:
    """
    Deve carregar o plugin.
    """

    plugin = DummyPlugin()

    plugin.load()

    assert plugin.loaded is True
    assert plugin.load_called is True


def test_load_is_idempotent() -> None:
    """
    load() não deve executar duas vezes.
    """

    plugin = DummyPlugin()

    plugin.load()

    plugin.load_called = False

    plugin.load()

    assert plugin.loaded is True
    assert plugin.load_called is False


def test_unload() -> None:
    """
    Deve descarregar o plugin.
    """

    plugin = DummyPlugin()

    plugin.load()
    plugin.unload()

    assert plugin.loaded is False
    assert plugin.unload_called is True


def test_unload_is_idempotent() -> None:
    """
    unload() não deve executar duas vezes.
    """

    plugin = DummyPlugin()

    plugin.unload()

    assert plugin.loaded is False
    assert plugin.unload_called is False


def test_repr_contains_main_information() -> None:
    """
    O __repr__ deve conter as principais informações.
    """

    plugin = DummyPlugin()

    representation = repr(plugin)

    assert "DummyPlugin" in representation
    assert "plugin_id='test'" in representation
    assert "name='Test Plugin'" in representation
    assert "version='1.0.0'" in representation
    assert "loaded=False" in representation
    assert "started=False" in representation

