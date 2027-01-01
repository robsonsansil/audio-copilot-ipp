"""
Testes do Metadata da Avid.
"""

from dataclasses import is_dataclass

from src.official_drivers.avid.metadata import (
    AVID_METADATA,
    AvidMetadata,
)


def create_metadata() -> AvidMetadata:
    return AvidMetadata()


def test_metadata_is_dataclass() -> None:
    assert is_dataclass(create_metadata())


def test_singleton_instance() -> None:
    assert isinstance(
        AVID_METADATA,
        AvidMetadata,
    )


def test_default_values() -> None:
    metadata = create_metadata()

    assert metadata.plugin_id == "avid"
    assert (
        metadata.plugin_name
        == "Avid Official Driver Plugin"
    )
    assert metadata.manufacturer == "Avid"
    assert metadata.version == "1.0.0"


def test_supported_families() -> None:
    metadata = create_metadata()

    assert metadata.supported_families == (
        "VENUE Series",
    )


def test_supported_models() -> None:
    metadata = create_metadata()

    assert "S6L-16C" in metadata.supported_models
    assert "S6L-24C" in metadata.supported_models
    assert "S6L-24D" in metadata.supported_models
    assert "S6L-32D" in metadata.supported_models
    assert "S6L-48D" in metadata.supported_models
    assert "S6L-64D" in metadata.supported_models
    assert "S6L-16D" in metadata.supported_models
    assert "Profile" in metadata.supported_models
    assert "Mix Rack" in metadata.supported_models
    assert "SC48" in metadata.supported_models


def test_identifier_property() -> None:
    metadata = create_metadata()

    assert metadata.identifier == metadata.plugin_id


def test_display_name_property() -> None:
    metadata = create_metadata()

    assert metadata.display_name == metadata.plugin_name


def test_legacy_manufacturer_name() -> None:
    metadata = create_metadata()

    assert (
        metadata.manufacturer_name()
        == metadata.manufacturer
    )


def test_legacy_name() -> None:
    metadata = create_metadata()

    assert metadata.name() == metadata.plugin_name


def test_legacy_version() -> None:
    metadata = create_metadata()

    assert metadata.version_str() == metadata.version


def test_legacy_families() -> None:
    metadata = create_metadata()

    assert metadata.families() == metadata.supported_families


def test_legacy_models() -> None:
    metadata = create_metadata()

    assert metadata.models() == metadata.supported_models


def test_repr() -> None:
    metadata = create_metadata()

    text = repr(metadata)

    assert "Avid" in text
    assert "Official Driver Plugin" in text
    assert "1.0.0" in text

