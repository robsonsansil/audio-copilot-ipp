"""
Testes para official_driver_framework.metadata.
"""

from official_driver_framework.constants import (
    DEFAULT_PLUGIN_VERSION,
    DEFAULT_PORT,
    DEFAULT_PROTOCOL,
    DEFAULT_SUPPORTED_PROTOCOLS,
    DEFAULT_TIMEOUT_SECONDS,
    FRAMEWORK_CONTRACT_VERSION,
    FRAMEWORK_VERSION,
)
from official_driver_framework.metadata import OfficialDriverMetadata


def create_metadata() -> OfficialDriverMetadata:
    return OfficialDriverMetadata(
        plugin_id="manufacturer.plugin",
        plugin_name="Manufacturer Official Driver Plugin",
        manufacturer="Manufacturer",
        supported_families=("Series A", "Series B"),
        supported_models=("Model 1", "Model 2"),
    )


def test_required_fields():
    metadata = create_metadata()

    assert metadata.plugin_id == "manufacturer.plugin"
    assert metadata.plugin_name == "Manufacturer Official Driver Plugin"
    assert metadata.manufacturer == "Manufacturer"


def test_default_values():
    metadata = create_metadata()

    assert metadata.version == DEFAULT_PLUGIN_VERSION
    assert metadata.framework_version == FRAMEWORK_VERSION
    assert metadata.contract_version == FRAMEWORK_CONTRACT_VERSION
    assert metadata.default_port == DEFAULT_PORT
    assert metadata.default_timeout == DEFAULT_TIMEOUT_SECONDS
    assert metadata.default_protocol == DEFAULT_PROTOCOL
    assert metadata.supported_protocols == DEFAULT_SUPPORTED_PROTOCOLS


def test_supported_families():
    metadata = create_metadata()

    assert metadata.supported_families == (
        "Series A",
        "Series B",
    )


def test_supported_models():
    metadata = create_metadata()

    assert metadata.supported_models == (
        "Model 1",
        "Model 2",
    )


def test_legacy_manufacturer_name():
    metadata = create_metadata()

    assert metadata.manufacturer_name() == metadata.manufacturer


def test_legacy_name():
    metadata = create_metadata()

    assert metadata.name() == metadata.plugin_name


def test_legacy_version_str():
    metadata = create_metadata()

    assert metadata.version_str() == metadata.version


def test_legacy_families():
    metadata = create_metadata()

    assert metadata.families() == metadata.supported_families


def test_legacy_models():
    metadata = create_metadata()

    assert metadata.models() == metadata.supported_models


def test_identifier_property():
    metadata = create_metadata()

    assert metadata.identifier == metadata.plugin_id


def test_display_name_property():
    metadata = create_metadata()

    assert metadata.display_name == metadata.plugin_name


def test_repr():
    metadata = create_metadata()

    text = repr(metadata)

    assert "Manufacturer" in text
    assert "Manufacturer Official Driver Plugin" in text
    assert DEFAULT_PLUGIN_VERSION in text


def test_metadata_is_frozen():
    metadata = create_metadata()

    try:
        metadata.plugin_name = "Novo Nome"
        modified = True
    except Exception:
        modified = False

    assert modified is False


def test_metadata_slots():
    metadata = create_metadata()

    assert hasattr(metadata, "__slots__")


def test_identifier_equals_plugin_id():
    metadata = create_metadata()

    assert metadata.identifier == metadata.plugin_id


def test_display_name_equals_plugin_name():
    metadata = create_metadata()

    assert metadata.display_name == metadata.plugin_name


def test_supported_protocols_is_tuple():
    metadata = create_metadata()

    assert isinstance(metadata.supported_protocols, tuple)


def test_supported_protocols_contains_default():
    metadata = create_metadata()

    assert DEFAULT_PROTOCOL in metadata.supported_protocols
