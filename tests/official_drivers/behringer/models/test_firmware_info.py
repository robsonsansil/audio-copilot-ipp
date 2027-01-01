"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Firmware information model.
"""

from src.official_drivers.behringer.models.firmware_info import (
    FirmwareInfo,
)


def test_default_values() -> None:
    """
    Deve iniciar com os valores padrão.
    """

    firmware = FirmwareInfo()

    assert firmware.manufacturer == "Behringer"
    assert firmware.family == "X32"
    assert firmware.model == ""
    assert firmware.version == ""
    assert firmware.build == ""
    assert firmware.release_date == ""
    assert firmware.minimum_supported_version == ""
    assert firmware.compatible is True
    assert firmware.official is True
    assert firmware.beta is False


def test_custom_values() -> None:
    """
    Deve armazenar corretamente os valores informados.
    """

    firmware = FirmwareInfo(
        model="X32 Rack",
        version="4.09",
        build="20261101",
        release_date="2026-11-01",
        minimum_supported_version="4.00",
        compatible=False,
        official=False,
        beta=True,
    )

    assert firmware.model == "X32 Rack"
    assert firmware.version == "4.09"
    assert firmware.build == "20261101"
    assert firmware.release_date == "2026-11-01"
    assert firmware.minimum_supported_version == "4.00"
    assert firmware.compatible is False
    assert firmware.official is False
    assert firmware.beta is True


def test_is_supported_returns_true() -> None:
    """
    Deve retornar True quando o firmware é compatível.
    """

    firmware = FirmwareInfo(
        compatible=True,
    )

    assert firmware.is_supported() is True


def test_is_supported_returns_false() -> None:
    """
    Deve retornar False quando o firmware não é compatível.
    """

    firmware = FirmwareInfo(
        compatible=False,
    )

    assert firmware.is_supported() is False


def test_is_beta_returns_true() -> None:
    """
    Deve retornar True para firmware beta.
    """

    firmware = FirmwareInfo(
        beta=True,
    )

    assert firmware.is_beta() is True


def test_is_beta_returns_false() -> None:
    """
    Deve retornar False para firmware estável.
    """

    firmware = FirmwareInfo(
        beta=False,
    )

    assert firmware.is_beta() is False


def test_repr_contains_main_information() -> None:
    """
    Deve gerar uma representação textual útil.
    """

    firmware = FirmwareInfo(
        model="X32 Compact",
        version="4.09",
        compatible=True,
    )

    representation = repr(firmware)

    assert "FirmwareInfo" in representation
    assert "model='X32 Compact'" in representation
    assert "version='4.09'" in representation
    assert "compatible=True" in representation
