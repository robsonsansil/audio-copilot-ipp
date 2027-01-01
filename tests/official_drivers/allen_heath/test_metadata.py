"""
Tests for Allen & Heath Official Driver Plugin metadata.
"""

from official_driver_framework.constants import (
    DEFAULT_PLUGIN_VERSION,
    FRAMEWORK_CONTRACT_VERSION,
    FRAMEWORK_VERSION,
)

from src.official_drivers.allen_heath.metadata import (
    ALLEN_HEATH_METADATA,
)


def test_default_values() -> None:
    """
    Deve possuir os metadados padrão do plugin.
    """

    metadata = ALLEN_HEATH_METADATA

    assert metadata.plugin_id == "allen_heath"

    assert (
        metadata.plugin_name
        == "Allen & Heath Official Driver Plugin"
    )

    assert (
        metadata.manufacturer
        == "Allen & Heath"
    )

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

    assert metadata.website == (
        "https://www.allen-heath.com"
    )

    assert metadata.author == "Audio Copilot"
    assert metadata.license == "MIT"


def test_supported_families() -> None:
    """
    Deve conter as famílias suportadas.
    """

    metadata = ALLEN_HEATH_METADATA

    assert metadata.supported_families == (
        "SQ Series",
        "Qu Series",
        "Avantis Series",
        "dLive Series",
        "CQ Series",
    )

    assert metadata.supports_family(
        "SQ Series"
    )

    assert metadata.supports_family(
        "Qu Series"
    )

    assert metadata.supports_family(
        "Avantis Series"
    )

    assert metadata.supports_family(
        "dLive Series"
    )

    assert metadata.supports_family(
        "CQ Series"
    )

    assert not metadata.supports_family(
        "Unknown"
    )


def test_supported_models() -> None:
    """
    Deve conter os modelos suportados.
    """

    metadata = ALLEN_HEATH_METADATA

    assert "SQ5" in metadata.supported_models
    assert "Qu32" in metadata.supported_models
    assert "Avantis" in metadata.supported_models
    assert "dLive C3500" in metadata.supported_models
    assert "CQ20B" in metadata.supported_models

    assert metadata.supports_model("SQ5")
    assert metadata.supports_model("Qu32")
    assert metadata.supports_model("Avantis")
    assert metadata.supports_model("dLive C3500")
    assert metadata.supports_model("CQ20B")

    assert not metadata.supports_model(
        "Unknown"
    )


def test_supported_protocols() -> None:
    """
    Deve possuir protocolos suportados.
    """

    metadata = ALLEN_HEATH_METADATA

    assert metadata.supported_protocols
    assert metadata.default_protocol


def test_connection_defaults() -> None:
    """
    Deve possuir parâmetros padrão de conexão.
    """

    metadata = ALLEN_HEATH_METADATA

    assert metadata.default_timeout > 0


def test_aliases() -> None:
    """
    Deve manter compatibilidade com aliases.
    """

    metadata = ALLEN_HEATH_METADATA

    assert metadata.identifier == metadata.plugin_id

    assert (
        metadata.display_name
        == metadata.plugin_name
    )

    assert (
        metadata.manufacturer_name()
        == metadata.manufacturer
    )

    assert (
        metadata.name()
        == metadata.plugin_name
    )

    assert (
        metadata.version_str()
        == metadata.version
    )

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
    O __repr__ deve conter as principais informações.
    """

    representation = repr(
        ALLEN_HEATH_METADATA
    )

    assert (
        "OfficialDriverMetadata"
        in representation
    )

    assert "allen_heath" in representation.lower()
    assert "Allen & Heath" in representation
    assert DEFAULT_PLUGIN_VERSION in representation

