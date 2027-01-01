"""
Testes do Metadata da DiGiCo.
"""

from dataclasses import is_dataclass

from src.official_drivers.digico.metadata import (
    DIGICO_METADATA,
    DiGiCoMetadata,
)


def create_metadata() -> DiGiCoMetadata:
    return DiGiCoMetadata()


def test_metadata_is_dataclass() -> None:
    assert is_dataclass(create_metadata())


def test_singleton_instance() -> None:
    assert isinstance(
        DIGICO_METADATA,
        DiGiCoMetadata,
    )


def test_default_values() -> None:
    metadata = create_metadata()

    assert metadata.plugin_id == "digico"
    assert (
        metadata.plugin_name
        == "DiGiCo Official Driver Plugin"
    )
    assert metadata.manufacturer == "DiGiCo"
    assert metadata.version == "1.0.0"


def test_supported_families() -> None:
    metadata = create_metadata()

    assert metadata.supported_families == (
        "Quantum Series",
        "SD Series",
        "S Series",
    )


def test_supported_models() -> None:
    metadata = create_metadata()

    assert "Quantum225" in metadata.supported_models
    assert "Quantum338" in metadata.supported_models
    assert "Quantum852" in metadata.supported_models

    assert "SD9" in metadata.supported_models
    assert "SD10" in metadata.supported_models
    assert "SD11" in metadata.supported_models
    assert "SD12" in metadata.supported_models
    assert "SD5" in metadata.supported_models
    assert "SD7" in metadata.supported_models

    assert "S21" in metadata.supported_models
    assert "S31" in metadata.supported_models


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

    assert "DiGiCo" in text
    assert "Official Driver Plugin" in text
    assert "1.0.0" in text

