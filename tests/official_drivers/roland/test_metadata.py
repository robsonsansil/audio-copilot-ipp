"""
Testes do Metadata da Roland.
"""

from dataclasses import is_dataclass

from src.official_drivers.roland.metadata import (
    ROLAND_METADATA,
    RolandMetadata,
)


def create_metadata() -> RolandMetadata:
    return RolandMetadata()


def test_metadata_is_dataclass() -> None:
    assert is_dataclass(create_metadata())


def test_singleton_instance() -> None:
    assert isinstance(
        ROLAND_METADATA,
        RolandMetadata,
    )


def test_default_values() -> None:
    metadata = create_metadata()

    assert metadata.plugin_id == "roland"
    assert (
        metadata.plugin_name
        == "Roland Official Driver Plugin"
    )
    assert metadata.manufacturer == "Roland"
    assert metadata.version == "1.0.0"


def test_supported_families() -> None:
    metadata = create_metadata()

    assert metadata.supported_families == (
        "V-Mixing Series",
        "M Series",
    )


def test_supported_models() -> None:
    metadata = create_metadata()

    # V-Mixing Series
    assert "M-200i" in metadata.supported_models
    assert "M-300" in metadata.supported_models
    assert "M-380" in metadata.supported_models
    assert "M-400" in metadata.supported_models
    assert "M-480" in metadata.supported_models
    assert "M-5000" in metadata.supported_models

    # M Series
    assert "M-48" in metadata.supported_models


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

    assert "Roland" in text
    assert "Official Driver Plugin" in text
    assert "1.0.0" in text

