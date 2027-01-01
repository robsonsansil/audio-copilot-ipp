"""
Testes do Metadata da PreSonus.
"""

from dataclasses import is_dataclass

from src.official_drivers.presonus.metadata import (
    PRESONUS_METADATA,
    PreSonusMetadata,
)


def create_metadata() -> PreSonusMetadata:
    return PreSonusMetadata()


def test_metadata_is_dataclass() -> None:
    assert is_dataclass(create_metadata())


def test_singleton_instance() -> None:
    assert isinstance(
        PRESONUS_METADATA,
        PreSonusMetadata,
    )


def test_default_values() -> None:
    metadata = create_metadata()

    assert metadata.plugin_id == "presonus"
    assert (
        metadata.plugin_name
        == "PreSonus Official Driver Plugin"
    )
    assert metadata.manufacturer == "PreSonus"
    assert metadata.version == "1.0.0"


def test_supported_families() -> None:
    metadata = create_metadata()

    assert metadata.supported_families == (
        "StudioLive Series",
    )


def test_supported_models() -> None:
    metadata = create_metadata()

    assert "StudioLive 16" in metadata.supported_models
    assert "StudioLive 24" in metadata.supported_models
    assert "StudioLive 32" in metadata.supported_models

    assert "StudioLive 16R" in metadata.supported_models
    assert "StudioLive 24R" in metadata.supported_models
    assert "StudioLive 32R" in metadata.supported_models

    assert "StudioLive AI 16.4.2" in metadata.supported_models
    assert "StudioLive AI 24.4.2" in metadata.supported_models
    assert "StudioLive AI 32.4.2" in metadata.supported_models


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

    assert "PreSonus" in text
    assert "Official Driver Plugin" in text
    assert "1.0.0" in text

