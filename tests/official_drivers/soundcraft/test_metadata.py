"""
Audio Copilot

Official Driver Plugin
Soundcraft

Tests for plugin metadata.
"""

from official_driver_framework.constants import (
    DEFAULT_PLUGIN_VERSION,
    FRAMEWORK_CONTRACT_VERSION,
    FRAMEWORK_VERSION,
)

from src.official_drivers.soundcraft.metadata import (
    SOUNDCRAFT_METADATA,
)


def test_default_values() -> None:
    """
    Deve possuir os metadados padrão do plugin.
    """

    metadata = SOUNDCRAFT_METADATA

    assert metadata.plugin_id == "soundcraft"
    assert (
        metadata.plugin_name
        == "Soundcraft Official Driver Plugin"
    )
    assert metadata.manufacturer == "Soundcraft"

    assert metadata.version == DEFAULT_PLUGIN_VERSION
    assert (
        metadata.framework_version
        == FRAMEWORK_VERSION
    )
    assert (
        metadata.contract_version
        == FRAMEWORK_CONTRACT_VERSION
    )

    assert metadata.description
    assert (
        metadata.website
        == "https://www.soundcraft.com"
    )
    assert metadata.author == "Audio Copilot"
    assert metadata.license == "MIT"

    assert metadata.official is True
    assert metadata.enabled is True


def test_supported_families() -> None:
    """
    Deve conter as famílias suportadas.
    """

    metadata = SOUNDCRAFT_METADATA

    assert metadata.supported_families == (
        "Ui",
        "Vi",
        "Si",
    )

    assert metadata.supports_family("Ui")
    assert metadata.supports_family("Vi")
    assert metadata.supports_family("Si")
    assert not metadata.supports_family(
        "NotExists",
    )


def test_supported_models() -> None:
    """
    Deve conter os modelos suportados.
    """

    metadata = SOUNDCRAFT_METADATA

    assert "Ui24R" in metadata.supported_models
    assert "Vi5000" in metadata.supported_models
    assert "Si Impact" in metadata.supported_models

    assert metadata.supports_model("Ui24R")
    assert metadata.supports_model("Vi5000")
    assert metadata.supports_model("Si Impact")
    assert not metadata.supports_model(
        "Unknown",
    )


def test_supported_protocols() -> None:
    """
    Deve possuir protocolos suportados.
    """

    metadata = SOUNDCRAFT_METADATA

    assert metadata.supported_protocols
    assert metadata.default_protocol


def test_connection_defaults() -> None:
    """
    Deve possuir parâmetros padrão de conexão.
    """

    metadata = SOUNDCRAFT_METADATA

    assert metadata.default_timeout > 0


def test_aliases() -> None:
    """
    Deve manter compatibilidade com aliases.
    """

    metadata = SOUNDCRAFT_METADATA

    assert metadata.identifier == metadata.plugin_id
    assert (
        metadata.display_name
        == metadata.plugin_name
    )

    assert (
        metadata.manufacturer_name()
        == metadata.manufacturer
    )
    assert metadata.name() == metadata.plugin_name
    assert metadata.version_str() == metadata.version
    assert (
        metadata.plugin_version
        == metadata.version
    )
    assert (
        metadata.families()
        == metadata.supported_families
    )
    assert (
        metadata.models()
        == metadata.supported_models
    )


def test_repr_contains_main_information() -> None:
    """
    O __repr__ deve conter as principais
    informações.
    """

    representation = repr(
        SOUNDCRAFT_METADATA,
    )

    assert "OfficialDriverMetadata" in representation
    assert "soundcraft" in representation.lower()
    assert "Soundcraft" in representation
    assert (
        DEFAULT_PLUGIN_VERSION
        in representation
    )

