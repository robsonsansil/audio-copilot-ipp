"""
Tests for OfficialDriverMetadata.
"""

from official_driver_framework.constants import (
    DEFAULT_PLUGIN_VERSION,
    FRAMEWORK_CONTRACT_VERSION,
    FRAMEWORK_VERSION,
)
from official_driver_framework.metadata import (
    OfficialDriverMetadata,
)


def create_metadata() -> OfficialDriverMetadata:
    """
    Cria uma instância padrão para os testes.
    """

    return OfficialDriverMetadata(
        plugin_id="test_plugin",
        plugin_name="Test Plugin",
        manufacturer="Test Manufacturer",
        description="Test description",
        website="https://example.com",
        supported_families=(
            "Family A",
            "Family B",
        ),
        supported_models=(
            "Model 1",
            "Model 2",
        ),
    )


def test_default_values() -> None:
    """
    Deve criar os metadados corretamente.
    """

    metadata = create_metadata()

    assert metadata.plugin_id == "test_plugin"
    assert metadata.plugin_name == "Test Plugin"
    assert metadata.manufacturer == "Test Manufacturer"

    assert metadata.version == DEFAULT_PLUGIN_VERSION
    assert (
        metadata.framework_version
        == FRAMEWORK_VERSION
    )
    assert (
        metadata.contract_version
        == FRAMEWORK_CONTRACT_VERSION
    )

    assert metadata.description == "Test description"
    assert metadata.website == "https://example.com"
    assert metadata.author == "Audio Copilot"
    assert metadata.license == "MIT"


def test_aliases() -> None:
    """
    Deve manter compatibilidade com aliases.
    """

    metadata = create_metadata()

    assert metadata.identifier == metadata.plugin_id
    assert metadata.display_name == metadata.plugin_name
    assert metadata.plugin_version == metadata.version

    assert (
        metadata.manufacturer_name()
        == metadata.manufacturer
    )
    assert metadata.name() == metadata.plugin_name
    assert metadata.version_str() == metadata.version
    assert metadata.families() == (
        metadata.supported_families
    )
    assert metadata.models() == (
        metadata.supported_models
    )


def test_supports_family() -> None:
    """
    Deve validar famílias suportadas.
    """

    metadata = create_metadata()

    assert metadata.supports_family("Family A")
    assert metadata.supports_family("Family B")
    assert not metadata.supports_family(
        "Unknown"
    )


def test_supports_model() -> None:
    """
    Deve validar modelos suportados.
    """

    metadata = create_metadata()

    assert metadata.supports_model("Model 1")
    assert metadata.supports_model("Model 2")
    assert not metadata.supports_model(
        "Unknown"
    )


def test_default_connection_values() -> None:
    """
    Deve possuir parâmetros padrão de conexão.
    """

    metadata = create_metadata()

    assert metadata.supported_protocols
    assert metadata.default_protocol
    assert metadata.default_timeout > 0


def test_repr_contains_main_information() -> None:
    """
    O __repr__ deve conter as principais
    informações do plugin.
    """

    metadata = create_metadata()

    representation = repr(metadata)

    assert "OfficialDriverMetadata" in representation
    assert "test_plugin" in representation
    assert "Test Manufacturer" in representation
    assert "Test Plugin" in representation
    assert DEFAULT_PLUGIN_VERSION in representation

