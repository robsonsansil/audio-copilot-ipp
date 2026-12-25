"""
Audio Copilot

Official Driver Plugin
Midas

Tests for plugin metadata.
"""

from src.official_drivers.midas.metadata import (
    MidasPluginMetadata,
)


def test_default_values() -> None:
    """
    Deve criar os metadados com os valores padrão.
    """

    metadata = MidasPluginMetadata()

    assert metadata.name == "Midas Official Driver"
    assert metadata.manufacturer == "Midas"
    assert metadata.version == "1.0.0"
    assert metadata.api_version == "1.0"
    assert metadata.author == "Audio Copilot"
    assert metadata.license == "MIT"
    assert (
        metadata.description
        == "Official Driver Plugin for Midas digital consoles."
    )
    assert (
        metadata.website
        == "https://www.midasconsoles.com"
    )
    assert metadata.enabled is True
    assert metadata.supports_hot_reload is True


def test_is_enabled() -> None:
    """
    Deve informar corretamente se o plugin está habilitado.
    """

    enabled = MidasPluginMetadata()

    disabled = MidasPluginMetadata(
        enabled=False,
    )

    assert enabled.is_enabled() is True
    assert disabled.is_enabled() is False


def test_identifier() -> None:
    """
    Deve gerar o identificador único do plugin.
    """

    metadata = MidasPluginMetadata()

    assert (
        metadata.identifier()
        == "Midas:Midas Official Driver:1.0.0"
    )


def test_repr_contains_main_information() -> None:
    """
    O __repr__ deve conter as principais informações.
    """

    metadata = MidasPluginMetadata()

    representation = repr(metadata)

    assert "MidasPluginMetadata" in representation
    assert "Midas Official Driver" in representation
    assert "1.0.0" in representation
    assert "enabled=True" in representation