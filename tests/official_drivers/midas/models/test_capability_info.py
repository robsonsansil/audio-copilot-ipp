"""
Tests for CapabilityInfo.

Audio Copilot

Official Driver Plugin
Midas
"""

from dataclasses import FrozenInstanceError

import pytest

from src.official_drivers.midas.models.capability_info import (
    CapabilityInfo,
)


def test_default_values() -> None:
    """
    Deve criar a classe com os valores padrão.
    """

    capability = CapabilityInfo(
        name="Mute",
    )

    assert capability.name == "Mute"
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
        name="EQ",
        description="Equalizador paramétrico",
        category="Channel",
        supported=False,
        enabled=False,
        experimental=True,
        requires_connection=True,
        minimum_firmware="1.18",
        tags=("eq", "channel", "audio"),
    )

    assert capability.name == "EQ"
    assert capability.description == (
        "Equalizador paramétrico"
    )
    assert capability.category == "Channel"
    assert capability.supported is False
    assert capability.enabled is False
    assert capability.experimental is True
    assert capability.requires_connection is True
    assert capability.minimum_firmware == "1.18"
    assert capability.tags == (
        "eq",
        "channel",
        "audio",
    )


def test_is_available_returns_true() -> None:
    """
    Deve retornar True quando suportada e habilitada.
    """

    capability = CapabilityInfo(
        name="Gain",
    )

    assert capability.is_available() is True


def test_is_available_returns_false_when_not_supported() -> None:
    """
    Deve retornar False quando não suportada.
    """

    capability = CapabilityInfo(
        name="Gain",
        supported=False,
    )

    assert capability.is_available() is False


def test_is_available_returns_false_when_disabled() -> None:
    """
    Deve retornar False quando desabilitada.
    """

    capability = CapabilityInfo(
        name="Gain",
        enabled=False,
    )

    assert capability.is_available() is False


def test_is_experimental_returns_true() -> None:
    """
    Deve identificar uma capacidade experimental.
    """

    capability = CapabilityInfo(
        name="AI",
        experimental=True,
    )

    assert capability.is_experimental() is True


def test_is_experimental_returns_false() -> None:
    """
    Deve identificar uma capacidade estável.
    """

    capability = CapabilityInfo(
        name="AI",
    )

    assert capability.is_experimental() is False


def test_requires_active_connection_returns_true() -> None:
    """
    Deve indicar quando a capacidade exige conexão ativa.
    """

    capability = CapabilityInfo(
        name="Remote Control",
        requires_connection=True,
    )

    assert (
        capability.requires_active_connection()
        is True
    )


def test_requires_active_connection_returns_false() -> None:
    """
    Deve indicar quando a capacidade não exige conexão.
    """

    capability = CapabilityInfo(
        name="Offline Editor",
    )

    assert (
        capability.requires_active_connection()
        is False
    )


def test_repr_contains_main_information() -> None:
    """
    Deve gerar uma representação textual contendo as
    principais informações.
    """

    capability = CapabilityInfo(
        name="Mute",
        category="Channel",
        supported=True,
        enabled=True,
    )

    text = repr(capability)

    assert "CapabilityInfo" in text
    assert "Mute" in text
    assert "Channel" in text
    assert "supported=True" in text
    assert "enabled=True" in text


def test_dataclass_is_frozen() -> None:
    """
    Não deve permitir alteração dos atributos.
    """

    capability = CapabilityInfo(
        name="Gain",
    )

    with pytest.raises(FrozenInstanceError):
        capability.name = "EQ"
