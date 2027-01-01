"""
Audio Copilot

Official Driver Plugin
Midas

Tests for plugin metadata.
"""

from src.official_drivers.midas.metadata import (
    MIDAS_METADATA,
    MidasMetadata,
)


def test_default_values() -> None:
    """
    Deve criar os metadados com os valores padrão.
    """

    metadata = MidasMetadata()

    assert metadata.plugin_id == "midas"
    assert metadata.manufacturer == "Midas"
    assert metadata.plugin_name == "Midas Official Driver Plugin"
    assert metadata.version == "1.0.0"
    assert metadata.framework_version == "1.0.0"
    assert metadata.contract_version == 1
    assert (
        metadata.description
        == "Official Audio Copilot plugin for Midas digital consoles."
    )
    assert (
        metadata.website
        == "https://www.midasconsoles.com"
    )
    assert metadata.author == "Audio Copilot"
    assert metadata.license == "MIT"
    assert metadata.official is True
    assert metadata.enabled is True


def test_supported_families() -> None:
    """
    Valida as famílias suportadas.
    """

    expected = (
        "M32",
        "Heritage",
    )

    assert MIDAS_METADATA.supported_families == expected


def test_supported_models() -> None:
    """
    Valida os modelos suportados.
    """

    expected = (
        "M32",
        "M32R",
        "M32C",
        "Heritage-D",
        "Heritage 3000",
    )

    assert MIDAS_METADATA.supported_models == expected


def test_metadata_instance() -> None:
    """
    Deve expor uma instância singleton dos metadados.
    """

    assert isinstance(MIDAS_METADATA, MidasMetadata)


def test_metadata_is_frozen() -> None:
    """
    Os metadados devem ser imutáveis.
    """

    import pytest

    with pytest.raises(AttributeError):
        MIDAS_METADATA.version = "2.0.0"
