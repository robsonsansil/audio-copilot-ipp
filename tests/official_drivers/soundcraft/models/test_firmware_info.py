"""
Tests for Firmware Info.
"""

from src.official_drivers.soundcraft.models.firmware_info import (
    FirmwareInfo,
)


def test_should_create_firmware_info() -> None:
    firmware = FirmwareInfo(version="3.4.1")

    assert firmware.version == "3.4.1"
    assert firmware.build == ""
    assert firmware.release_date == ""


def test_should_return_identifier_without_build() -> None:
    firmware = FirmwareInfo(version="3.4.1")

    assert firmware.identifier == "3.4.1"


def test_should_return_identifier_with_build() -> None:
    firmware = FirmwareInfo(
        version="3.4.1",
        build="12345",
    )

    assert firmware.identifier == "3.4.1 (12345)"


def test_should_detect_build() -> None:
    firmware = FirmwareInfo(
        version="3.4.1",
        build="12345",
    )

    assert firmware.has_build is True


def test_should_detect_missing_build() -> None:
    firmware = FirmwareInfo(version="3.4.1")

    assert firmware.has_build is False


def test_should_detect_release_date() -> None:
    firmware = FirmwareInfo(
        version="3.4.1",
        release_date="2025-01-15",
    )

    assert firmware.has_release_date is True


def test_should_detect_missing_release_date() -> None:
    firmware = FirmwareInfo(version="3.4.1")

    assert firmware.has_release_date is False


def test_should_reset_optional_information() -> None:
    firmware = FirmwareInfo(
        version="3.4.1",
        build="12345",
        release_date="2025-01-15",
    )

    firmware.reset()

    assert firmware.build == ""
    assert firmware.release_date == ""
    assert firmware.has_build is False
    assert firmware.has_release_date is False
    assert firmware.identifier == "3.4.1"


def test_should_return_repr() -> None:
    firmware = FirmwareInfo(
        version="3.4.1",
        build="12345",
    )

    expected = (
        "FirmwareInfo("
        "version='3.4.1', "
        "build='12345')"
    )

    assert repr(firmware) == expected
