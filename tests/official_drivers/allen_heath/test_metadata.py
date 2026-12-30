"""
Testes do Metadata da Allen & Heath.
"""

from dataclasses import is_dataclass

from src.official_drivers.allen_heath.metadata import (
    ALLEN_HEATH_METADATA,
    AllenHeathMetadata,
)


def create_metadata() -> AllenHeathMetadata:
    return AllenHeathMetadata()


def test_metadata_is_dataclass() -> None:
    assert is_dataclass(create_metadata())


def test_singleton_instance() -> None:
    assert isinstance(
        ALLEN_HEATH_METADATA,
        AllenHeathMetadata,
    )


def test_default_values() -> None:
    metadata = create_metadata()

    assert metadata.plugin_id == "allen_heath"
    assert (
        metadata.plugin_name
        == "Allen & Heath Official Driver Plugin"
    )
    assert metadata.manufacturer == "Allen & Heath"
    assert metadata.version == "1.0.0"


def test_supported_families() -> None:
    metadata = create_metadata()

    assert metadata.supported_families == (
        "SQ Series",
        "Qu Series",
        "Avantis Series",
        "dLive Series",
        "CQ Series",
    )


def test_supported_models() -> None:
    metadata = create_metadata()

    assert "SQ5" in metadata.supported_models
    assert "SQ6" in metadata.supported_models
    assert "SQ7" in metadata.supported_models
    assert "Qu16" in metadata.supported_models
    assert "Qu24" in metadata.supported_models
    assert "Qu32" in metadata.supported_models
    assert "Avantis Solo" in metadata.supported_models
    assert "Avantis" in metadata.supported_models
    assert "dLive C1500" in metadata.supported_models
    assert "dLive S7000" in metadata.supported_models
    assert "CQ12T" in metadata.supported_models
    assert "CQ18T" in metadata.supported_models
    assert "CQ20B" in metadata.supported_models


def test_plugin_name_property() -> None:
    metadata = create_metadata()

    assert (
        metadata.display_name
        == metadata.plugin_name
    )


def test_identifier_property() -> None:
    metadata = create_metadata()

    assert metadata.identifier == metadata.plugin_id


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


def test_legacy_manufacturer_name() -> None:
    metadata = create_metadata()

    assert (
        metadata.manufacturer_name()
        == metadata.manufacturer
    )


def test_repr() -> None:
    metadata = create_metadata()

    text = repr(metadata)

    assert "Allen & Heath" in text
    assert "Official Driver Plugin" in text
    assert "1.0.0" in text
