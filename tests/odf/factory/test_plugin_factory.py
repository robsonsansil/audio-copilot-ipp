"""
Tests for PluginFactory.
"""

from __future__ import annotations

from official_driver_framework.connection_info import OfficialConnectionInfo
from official_driver_framework.factory.plugin_factory import PluginFactory
from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.official_driver_plugin import OfficialDriverPlugin
from official_driver_framework.plugin_context import PluginContext


class DummyPlugin(OfficialDriverPlugin):
    """Dummy plugin used for tests."""

    def _do_load(self) -> None:
        pass

    def _do_unload(self) -> None:
        pass


def create_metadata() -> OfficialDriverMetadata:
    """Creates metadata for tests."""

    return OfficialDriverMetadata(
        plugin_id="dummy",
        plugin_name="Dummy Plugin",
        manufacturer="Audio Copilot",
        version="1.0.0",
        framework_version="1.0.0",
        contract_version=1,
        description="Dummy plugin",
        website="https://example.com",
        author="OpenAI",
        license="MIT",
        supported_families=("Dummy",),
        supported_models=("Dummy Model",),
        supported_protocols=("TCP",),
        default_port=1234,
        default_timeout=5.0,
        default_protocol="TCP",
        enabled=True,
        official=True,
    )


def test_create_plugin() -> None:
    """Should create a plugin instance."""

    plugin = PluginFactory.create(
        DummyPlugin,
        metadata=create_metadata(),
    )

    assert isinstance(plugin, DummyPlugin)
    assert isinstance(plugin, OfficialDriverPlugin)


def test_create_plugin_with_context() -> None:
    """Should pass the context to the plugin."""

    context = PluginContext.default()

    plugin = PluginFactory.create(
        DummyPlugin,
        metadata=create_metadata(),
        context=context,
    )

    assert plugin.context is context


def test_create_plugin_with_connection() -> None:
    """Should pass the connection information to the plugin."""

    connection = OfficialConnectionInfo()

    plugin = PluginFactory.create(
        DummyPlugin,
        metadata=create_metadata(),
        connection=connection,
    )

    assert plugin.connection is connection


def test_create_plugin_passes_all_arguments() -> None:
    """Should forward all constructor arguments."""

    metadata = create_metadata()
    context = PluginContext.default()
    connection = OfficialConnectionInfo()

    plugin = PluginFactory.create(
        DummyPlugin,
        metadata=metadata,
        context=context,
        connection=connection,
    )

    assert plugin.metadata is metadata
    assert plugin.context is context
    assert plugin.connection is connection

