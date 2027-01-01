"""
Testes do Metadata da Duonn.
"""

from dataclasses import is_dataclass

from src.official_drivers.duonn.metadata import (
    DUONN_METADATA,
    DuonnMetadata,
)


def create_metadata() -> DuonnMetadata:
    return DuonnMetadata()


def test_metadata_is_dataclass() -> None:
    assert is_dataclass(create_metadata())


def test_singleton_instance() -> None:
    assert isinstance(
        DUONN_METADATA,
        DuonnMetadata,
    )


def test_default_values() -> None:
    metadata = create_metadata()

    assert metadata.plugin_id == "duonn"
    assert (
        metadata.plugin_name
        == "Duonn Official Driver Plugin"
    )
    assert metadata.manufacturer == "Duonn"
    assert metadata.version == "1.0.0"


def test_supported_families() -> None:
    metadata = create_metadata()

    assert metadata.supported_families == (
        "Atrium Series",
        "DM Series",
        "Axios Series",
    )


def test_supported_models() -> None:
    metadata = create_metadata()

    assert "Atrium-8" in metadata.supported_models
    assert "Atrium-16" in metadata.supported_models
    assert "Atrium-24" in metadata.supported_models

    assert "DM16" in metadata.supported_models
    assert "DM24" in metadata.supported_models
    assert "DM32" in metadata.supported_models

    assert "Axios16" in metadata.supported_models
    assert "Axios24" in metadata.supported_models
    assert "Axios32" in metadata.supported_models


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

    assert "Duonn" in text
    assert "Official Driver Plugin" in text
    assert "1.0.0" in text

