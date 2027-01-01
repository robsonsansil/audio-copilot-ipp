"""
Testes do Metadata da Solid State Logic.
"""

from dataclasses import is_dataclass

from src.official_drivers.ssl.metadata import (
    SSL_METADATA,
    SSLMetadata,
)


def create_metadata() -> SSLMetadata:
    return SSLMetadata()


def test_metadata_is_dataclass() -> None:
    assert is_dataclass(create_metadata())


def test_singleton_instance() -> None:
    assert isinstance(
        SSL_METADATA,
        SSLMetadata,
    )


def test_default_values() -> None:
    metadata = create_metadata()

    assert metadata.plugin_id == "ssl"
    assert (
        metadata.plugin_name
        == "Solid State Logic Official Driver Plugin"
    )
    assert metadata.manufacturer == "Solid State Logic"
    assert metadata.version == "1.0.0"


def test_supported_families() -> None:
    metadata = create_metadata()

    assert metadata.supported_families == (
        "Live Series",
    )


def test_supported_models() -> None:
    metadata = create_metadata()

    assert "Live L100" in metadata.supported_models
    assert "Live L200" in metadata.supported_models
    assert "Live L300" in metadata.supported_models
    assert "Live L350" in metadata.supported_models
    assert "Live L500" in metadata.supported_models
    assert "Live L550" in metadata.supported_models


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

    assert "Solid State Logic" in text
    assert "Official Driver Plugin" in text
    assert "1.0.0" in text

