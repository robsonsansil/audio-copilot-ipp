"""
Tests for FirmwareInfo.

Audio Copilot

Official Driver Plugin
Midas
"""

from dataclasses import FrozenInstanceError

import pytest

from src.official_drivers.midas.models.firmware_info import (
    FirmwareInfo,
)


def test_default_values() -> None:
    """
    Deve criar a classe com os valores padrão.
    """

    firmware = FirmwareInfo()

    assert firmware.manufacturer == "Midas"
    assert firmware.family == ""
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
        family="M32",
        model="M32R",
        version="1.18",
        build="2026.01",
        release_date="2026-01-15",
        minimum_supported_version="1.10",
        compatible=False,
        official=False,
        beta=True,
    )

    assert firmware.family == "M32"
    assert firmware.model == "M32R"
    assert firmware.version == "1.18"
    assert firmware.build == "2026.01"
    assert firmware.release_date == "2026-01-15"
    assert firmware.minimum_supported_version == "1.10"
    assert firmware.compatible is False
    assert firmware.official is False
    assert firmware.beta is True


def test_is_supported_returns_true() -> None:
    """
    Deve retornar True quando o firmware for compatível.
    """

    firmware = FirmwareInfo(
        compatible=True,
    )

    assert firmware.is_supported() is True


def test_is_supported_returns_false() -> None:
    """
    Deve retornar False quando o firmware não for compatível.
    """

    firmware = FirmwareInfo(
        compatible=False,
    )

    assert firmware.is_supported() is False


def test_is_beta_returns_true() -> None:
    """
    Deve identificar um firmware beta.
    """

    firmware = FirmwareInfo(
        beta=True,
    )

    assert firmware.is_beta() is True


def test_is_beta_returns_false() -> None:
    """
    Deve identificar um firmware estável.
    """

    firmware = FirmwareInfo(
        beta=False,
    )

    assert firmware.is_beta() is False


def test_repr_contains_main_information() -> None:
    """
    Deve gerar uma representação textual contendo as
    principais informações.
    """

    firmware = FirmwareInfo(
        model="M32",
        version="1.18",
        compatible=True,
    )

    text = repr(firmware)

    assert "FirmwareInfo" in text
    assert "M32" in text
    assert "1.18" in text
    assert "compatible=True" in text


def test_dataclass_is_frozen() -> None:
    """
    Não deve permitir alteração dos atributos.
    """

    firmware = FirmwareInfo()

    with pytest.raises(FrozenInstanceError):
        firmware.version = "2.00"
