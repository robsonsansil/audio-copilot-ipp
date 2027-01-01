"""
Testes para os exports públicos do Official Driver Framework.
"""

from official_driver_framework import (
    DEFAULT_PROTOCOL,
    DEFAULT_SUPPORTED_PROTOCOLS,
    DEFAULT_TIMEOUT_SECONDS,
    FRAMEWORK_VERSION,
    OfficialCapabilities,
    OfficialCapability,
    OfficialConnectionInfo,
    OfficialDriverMetadata,
    OfficialDriverPlugin,
    PluginContext,
)


def test_framework_version_export():
    """FRAMEWORK_VERSION deve estar exportado."""
    assert FRAMEWORK_VERSION == "2.0.0"


def test_default_protocol_export():
    """DEFAULT_PROTOCOL deve estar exportado."""
    assert DEFAULT_PROTOCOL == "TCP"


def test_default_supported_protocols_export():
    """DEFAULT_SUPPORTED_PROTOCOLS deve estar exportado."""
    assert DEFAULT_SUPPORTED_PROTOCOLS == ("TCP",)


def test_default_timeout_export():
    """DEFAULT_TIMEOUT_SECONDS deve estar exportado."""
    assert DEFAULT_TIMEOUT_SECONDS == 5.0


def test_metadata_export():
    """OfficialDriverMetadata deve estar exportado."""
    assert OfficialDriverMetadata.__name__ == "OfficialDriverMetadata"


def test_driver_plugin_export():
    """OfficialDriverPlugin deve estar exportado."""
    assert OfficialDriverPlugin.__name__ == "OfficialDriverPlugin"


def test_connection_info_export():
    """OfficialConnectionInfo deve estar exportado."""
    assert OfficialConnectionInfo.__name__ == "OfficialConnectionInfo"


def test_plugin_context_export():
    """PluginContext deve estar exportado."""
    assert PluginContext.__name__ == "PluginContext"


def test_capability_export():
    """OfficialCapability deve estar exportado."""
    assert OfficialCapability.__name__ == "OfficialCapability"


def test_capabilities_export():
    """OfficialCapabilities deve estar exportado."""
    assert OfficialCapabilities.__name__ == "OfficialCapabilities"


def test_imported_classes_are_instantiable():
    """As classes exportadas devem ser utilizáveis."""

    metadata = OfficialDriverMetadata(
        plugin_id="test.plugin",
        plugin_name="Test Plugin",
        manufacturer="Test",
    )

    assert metadata.plugin_id == "test.plugin"

    context = PluginContext.default()
    assert context is not None

    connection = OfficialConnectionInfo()
    assert connection.host == "127.0.0.1"

    capability = OfficialCapability(
        _name="dca",
        _supported=True,
    )

    capabilities = OfficialCapabilities(
        items=(capability,),
    )

    assert capabilities.has("dca") is True


def test_all_exports_exist():
    """Todos os símbolos públicos devem existir."""

    import official_driver_framework as odf

    expected = {
        "FRAMEWORK_VERSION",
        "DEFAULT_PROTOCOL",
        "DEFAULT_SUPPORTED_PROTOCOLS",
        "DEFAULT_TIMEOUT_SECONDS",
        "OfficialDriverMetadata",
        "OfficialDriverPlugin",
        "OfficialConnectionInfo",
        "PluginContext",
        "OfficialCapability",
        "OfficialCapabilities",
    }

    assert expected.issubset(set(odf.__all__))

