"""
Testes unitÃ¡rios para official_driver_framework.official_driver_plugin.
"""

from official_driver_framework.connection_info import OfficialConnectionInfo
from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.official_driver_plugin import OfficialDriverPlugin
from official_driver_framework.plugin_context import PluginContext


class DummyPlugin(OfficialDriverPlugin):
    """ImplementaÃ§Ã£o mÃ­nima para testes."""

    def __init__(self, **kwargs):
        self.load_calls = 0
        self.unload_calls = 0
        self.validate_calls = 0
        super().__init__(**kwargs)

    def _validate_load(self) -> None:
        self.validate_calls += 1

    def _do_load(self) -> None:
        self.load_calls += 1

    def _do_unload(self) -> None:
        self.unload_calls += 1


def create_metadata() -> OfficialDriverMetadata:
    return OfficialDriverMetadata(
        plugin_id="dummy.plugin",
        plugin_name="Dummy Plugin",
        manufacturer="Dummy",
        supported_families=("Series",),
        supported_models=("Model",),
        supported_protocols=("TCP",),
        default_port=1234,
        default_timeout=8.0,
        default_protocol="TCP",
    )


def create_plugin() -> DummyPlugin:
    return DummyPlugin(metadata=create_metadata())


def test_create_plugin():
    plugin = create_plugin()

    assert plugin.metadata.plugin_id == "dummy.plugin"
    assert plugin.loaded is False
    assert plugin.connection is None
    assert isinstance(plugin.context, PluginContext)


def test_custom_context():
    context = PluginContext.default()

    plugin = DummyPlugin(
        metadata=create_metadata(),
        context=context,
    )

    assert plugin.context is context


def test_custom_connection():
    connection = OfficialConnectionInfo(
        host="192.168.0.100",
        port=5555,
    )

    plugin = DummyPlugin(
        metadata=create_metadata(),
        connection=connection,
    )

    assert plugin.connection is connection


def test_metadata_shortcuts():
    plugin = create_plugin()

    assert plugin.manufacturer == "Dummy"
    assert plugin.plugin_id == "dummy.plugin"
    assert plugin.plugin_name == "Dummy Plugin"
    assert plugin.version == "1.0.0"
    assert plugin.supported_families == ("Series",)
    assert plugin.supported_models == ("Model",)
    assert plugin.supported_protocols == ("TCP",)
    assert plugin.default_port == 1234
    assert plugin.default_timeout == 8.0
    assert plugin.default_protocol == "TCP"


def test_framework_information():
    plugin = create_plugin()

    assert plugin.framework_version
    assert plugin.contract_version == 2


def test_load():
    plugin = create_plugin()

    plugin.load()

    assert plugin.loaded is True
    assert plugin.validate_calls == 1
    assert plugin.load_calls == 1


def test_load_is_idempotent():
    plugin = create_plugin()

    plugin.load()
    plugin.load()

    assert plugin.loaded is True
    assert plugin.validate_calls == 1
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
    assert plugin.loaded is False


def test_unload_without_load():
    plugin = create_plugin()

    plugin.unload()

    assert plugin.unload_calls == 0
    assert plugin.loaded is False


def test_repr():
    plugin = create_plugin()

    representation = repr(plugin)

    assert "DummyPlugin" in representation
    assert "Dummy" in representation
    assert "Dummy Plugin" in representation
    assert "loaded=False" in representation
