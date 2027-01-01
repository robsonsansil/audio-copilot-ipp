"""
Testes do Metadata da Yamaha.
"""

from dataclasses import is_dataclass

from src.official_drivers.yamaha.metadata import (
    YAMAHA_METADATA,
    YamahaMetadata,
)


def create_metadata() -> YamahaMetadata:
    return YamahaMetadata()


def test_metadata_is_dataclass() -> None:
    assert is_dataclass(create_metadata())


def test_singleton_instance() -> None:
    assert isinstance(
        YAMAHA_METADATA,
        YamahaMetadata,
    )


def test_default_values() -> None:
    metadata = create_metadata()

    assert metadata.plugin_id == "yamaha"
    assert (
        metadata.plugin_name
        == "Yamaha Official Driver Plugin"
    )
    assert metadata.manufacturer == "Yamaha"
    assert metadata.version == "1.0.0"


def test_supported_protocols() -> None:
    metadata = create_metadata()

    assert metadata.supported_protocols == (
        "Yamaha Console Protocol",
    )


def test_supported_families() -> None:
    metadata = create_metadata()

    assert metadata.supported_families == (
        "DM Series",
        "CL Series",
        "QL Series",
        "TF Series",
        "RIVAGE PM Series",
    )


def test_supported_models() -> None:
    metadata = create_metadata()

    # DM Series
    assert "DM3" in metadata.supported_models
    assert "DM3 Standard" in metadata.supported_models
    assert "DM3-D" in metadata.supported_models
    assert "DM7" in metadata.supported_models
    assert "DM7 Compact" in metadata.supported_models

    # CL Series
    assert "CL1" in metadata.supported_models
    assert "CL3" in metadata.supported_models
    assert "CL5" in metadata.supported_models

    # QL Series
    assert "QL1" in metadata.supported_models
    assert "QL5" in metadata.supported_models

    # TF Series
    assert "TF1" in metadata.supported_models
    assert "TF3" in metadata.supported_models
    assert "TF5" in metadata.supported_models
    assert "TF-Rack" in metadata.supported_models

    # RIVAGE PM Series
    assert "PM3" in metadata.supported_models
    assert "PM5" in metadata.supported_models
    assert "PM7" in metadata.supported_models
    assert "PM10" in metadata.supported_models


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

    assert "Yamaha" in text
    assert "Official Driver Plugin" in text
    assert "1.0.0" in text

