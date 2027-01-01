"""
Audio Copilot

Official Driver Plugin
Soundcraft

Tests - Pan Converter.
"""

from src.official_drivers.soundcraft.converters.pan_converter import (
    PanConverter,
)


def test_to_soundcraft_int():
    converter = PanConverter()

    assert converter.to_soundcraft(10) == 10.0


def test_to_soundcraft_float():
    converter = PanConverter()

    assert converter.to_soundcraft(12.5) == 12.5


def test_from_soundcraft_int():
    converter = PanConverter()

    assert converter.from_soundcraft(5) == 5.0


def test_from_soundcraft_float():
    converter = PanConverter()

    assert converter.from_soundcraft(-20.5) == -20.5


def test_validate_int():
    converter = PanConverter()

    assert converter.validate(10) is True


def test_validate_float():
    converter = PanConverter()

    assert converter.validate(10.5) is True


def test_validate_invalid():
    converter = PanConverter()

    assert converter.validate("10") is False


def test_repr():
    converter = PanConverter()

    assert repr(converter) == "PanConverter()"
