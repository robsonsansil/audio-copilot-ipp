"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Capability information model.
"""

from src.official_drivers.behringer.models.capability_info import (
    CapabilityInfo,
)


def test_default_values() -> None:
    """
    Deve iniciar com os valores padrão.
    """

    capability = CapabilityInfo(
        name="mute",
    )

    assert capability.name == "mute"
    assert capability.description == ""
    assert capability.category == "General"
    assert capability.supported is True
    assert capability.enabled is True
    assert capability.experimental is False
    assert capability.requires_connection is False
    assert capability.minimum_firmware == ""
    assert capability.tags == ()


def test_custom_values() -> None:
    """
    Deve armazenar corretamente os valores informados.
    """

    capability = CapabilityInfo(
        name="eq",
        description="Parametric equalizer",
        category="Channel",
        supported=False,
        enabled=False,
        experimental=True,
        requires_connection=True,
        minimum_firmware="4.09",
        tags=("eq", "channel", "processing"),
    )

    assert capability.name == "eq"
    assert capability.description == "Parametric equalizer"
    assert capability.category == "Channel"
    assert capability.supported is False
    assert capability.enabled is False
    assert capability.experimental is True
    assert capability.requires_connection is True
    assert capability.minimum_firmware == "4.09"
    assert capability.tags == (
        "eq",
        "channel",
        "processing",
    )


def test_is_available_when_supported_and_enabled() -> None:
    """
    Deve retornar True quando suportada e habilitada.
    """

    capability = CapabilityInfo(
        name="gain",
        supported=True,
        enabled=True,
    )

    assert capability.is_available() is True


def test_is_available_when_not_supported() -> None:
    """
    Deve retornar False quando não suportada.
    """

    capability = CapabilityInfo(
        name="gain",
        supported=False,
        enabled=True,
    )

    assert capability.is_available() is False


def test_is_available_when_disabled() -> None:
    """
    Deve retornar False quando desabilitada.
    """

    capability = CapabilityInfo(
        name="gain",
        supported=True,
        enabled=False,
    )

    assert capability.is_available() is False


def test_is_experimental_returns_true() -> None:
    """
    Deve retornar True para capacidade experimental.
    """

    capability = CapabilityInfo(
        name="feature",
        experimental=True,
    )

    assert capability.is_experimental() is True


def test_is_experimental_returns_false() -> None:
    """
    Deve retornar False para capacidade estável.
    """

    capability = CapabilityInfo(
        name="feature",
        experimental=False,
    )

    assert capability.is_experimental() is False


def test_requires_active_connection_returns_true() -> None:
    """
    Deve retornar True quando exige conexão ativa.
    """

    capability = CapabilityInfo(
        name="remote_control",
        requires_connection=True,
    )

    assert capability.requires_active_connection() is True


def test_requires_active_connection_returns_false() -> None:
    """
    Deve retornar False quando não exige conexão ativa.
    """

    capability = CapabilityInfo(
        name="offline_validation",
        requires_connection=False,
    )

    assert capability.requires_active_connection() is False


def test_repr_contains_main_information() -> None:
    """
    Deve gerar uma representação textual útil.
    """

    capability = CapabilityInfo(
        name="routing",
        category="Mixer",
        supported=True,
        enabled=False,
    )

    representation = repr(capability)

    assert "CapabilityInfo" in representation
    assert "name='routing'" in representation
    assert "category='Mixer'" in representation
    assert "supported=True" in representation
    assert "enabled=False" in representation
