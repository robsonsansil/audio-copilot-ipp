"""
Testes unitários para official_driver_framework.templates.network_plugin.
"""

from official_driver_framework.connection_info import OfficialConnectionInfo
from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.plugin_context import PluginContext
from official_driver_framework.templates.network_plugin import (
    NetworkDriverPlugin,
)


class DummyNetworkPlugin(NetworkDriverPlugin):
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
        plugin_id="dummy.network",
        plugin_name="Dummy Network Plugin",
        manufacturer="Dummy",
        supported_families=("Series",),
        supported_models=("Model",),
    )


def create_connection() -> OfficialConnectionInfo:
    return OfficialConnectionInfo(
        host="192.168.10.20",
        port=12345,
        protocol="TCP",
        timeout=8.5,
    )


def create_plugin() -> DummyNetworkPlugin:
    return DummyNetworkPlugin(
        metadata=create_metadata(),
        connection=create_connection(),
    )


def test_create_plugin():
    plugin = create_plugin()

    assert plugin.metadata.plugin_id == "dummy.network"
    assert plugin.loaded is False
    assert plugin.connection is not None


def test_default_connection():
    plugin = DummyNetworkPlugin(
        metadata=create_metadata(),
    )

    assert isinstance(plugin.connection, OfficialConnectionInfo)
    assert plugin.host == "127.0.0.1"
    assert plugin.port is None
    assert plugin.protocol == "TCP"
    assert plugin.timeout == 5.0


def test_custom_connection():
    connection = create_connection()

    plugin = DummyNetworkPlugin(
        metadata=create_metadata(),
        connection=connection,
    )

    assert plugin.connection is connection


def test_default_context():
    plugin = create_plugin()

    assert isinstance(plugin.context, PluginContext)


def test_custom_context():
    context = PluginContext.default()

    plugin = DummyNetworkPlugin(
        metadata=create_metadata(),
        connection=create_connection(),
        context=context,
    )

    assert plugin.context is context


def test_connection_shortcuts():
    plugin = create_plugin()

    assert plugin.host == "192.168.10.20"
    assert plugin.port == 12345
    assert plugin.protocol == "TCP"
    assert plugin.timeout == 8.5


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
    assert plugin.plugin_id == "dummy.network"
    assert plugin.plugin_name == "Dummy Network Plugin"
    assert plugin.supported_families == ("Series",)
    assert plugin.supported_models == ("Model",)


def test_repr():
    plugin = create_plugin()

    representation = repr(plugin)

    assert "DummyNetworkPlugin" in representation
    assert "Dummy" in representation
    assert "Dummy Network Plugin" in representation
    assert "192.168.10.20" in representation
    assert "12345" in representation
    assert "TCP" in representation
    assert "1.0.0" in representation

