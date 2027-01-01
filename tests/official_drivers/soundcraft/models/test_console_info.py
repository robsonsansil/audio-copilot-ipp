"""
Tests for Console Info.
"""

from src.official_drivers.soundcraft.models.console_info import (
    ConsoleInfo,
)


def test_should_create_console_info() -> None:
    info = ConsoleInfo(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
    )

    assert info.manufacturer == "Soundcraft"
    assert info.family == "Ui"
    assert info.model == "Ui24R"
    assert info.serial_number == ""
    assert info.firmware_version == ""


def test_should_return_identifier() -> None:
    info = ConsoleInfo(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
    )

    assert info.identifier == "Soundcraft Ui Ui24R"


def test_should_detect_serial_number() -> None:
    info = ConsoleInfo(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
        serial_number="SN123456",
    )

    assert info.has_serial_number is True


def test_should_detect_missing_serial_number() -> None:
    info = ConsoleInfo(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
    )

    assert info.has_serial_number is False


def test_should_detect_firmware() -> None:
    info = ConsoleInfo(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
        firmware_version="3.4.1",
    )

    assert info.has_firmware is True


def test_should_detect_missing_firmware() -> None:
    info = ConsoleInfo(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
    )

    assert info.has_firmware is False


def test_should_reset_optional_information() -> None:
    info = ConsoleInfo(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
        serial_number="SN123456",
        firmware_version="3.4.1",
    )

    info.reset()

    assert info.serial_number == ""
    assert info.firmware_version == ""
    assert info.has_serial_number is False
    assert info.has_firmware is False


def test_should_return_repr() -> None:
    info = ConsoleInfo(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
    )

    expected = (
        "ConsoleInfo("
        "manufacturer='Soundcraft', "
        "family='Ui', "
        "model='Ui24R')"
    )

    assert repr(info) == expected
