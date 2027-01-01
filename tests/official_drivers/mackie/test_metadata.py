"""
Testes do Metadata da Mackie.
"""

from dataclasses import is_dataclass

from src.official_drivers.mackie.metadata import (
    MACKIE_METADATA,
    MackieMetadata,
)


def create_metadata() -> MackieMetadata:
    return MackieMetadata()


def test_metadata_is_dataclass() -> None:
    assert is_dataclass(create_metadata())


def test_singleton_instance() -> None:
    assert isinstance(
        MACKIE_METADATA,
        MackieMetadata,
    )


def test_default_values() -> None:
    metadata = create_metadata()

    assert metadata.plugin_id == "mackie"
    assert (
        metadata.plugin_name
        == "Mackie Official Driver Plugin"
    )
    assert metadata.manufacturer == "Mackie"
    assert metadata.version == "1.0.0"


def test_supported_families() -> None:
    metadata = create_metadata()

    assert metadata.supported_families == (
        "DL Series",
        "ProDX Series",
    )


def test_supported_models() -> None:
    metadata = create_metadata()

    assert "DL16S" in metadata.supported_models
    assert "DL32S" in metadata.supported_models
    assert "DL806" in metadata.supported_models
    assert "DL1608" in metadata.supported_models

    assert "ProDX4" in metadata.supported_models
    assert "ProDX8" in metadata.supported_models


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

    assert "Mackie" in text
    assert "Official Driver Plugin" in text
    assert "1.0.0" in text

