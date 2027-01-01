"""
Tests for Mute Converter.
"""

from src.official_drivers.soundcraft.converters.mute_converter import (
    MuteConverter,
)


def test_create_mute_converter():
    converter = MuteConverter()

    assert isinstance(converter, MuteConverter)


def test_to_soundcraft_true():
    converter = MuteConverter()

    result = converter.to_soundcraft(True)

    assert result is True


def test_to_soundcraft_false():
    converter = MuteConverter()

    result = converter.to_soundcraft(False)

    assert result is False


def test_from_soundcraft_true():
    converter = MuteConverter()

    result = converter.from_soundcraft(True)

    assert result is True


def test_from_soundcraft_false():
    converter = MuteConverter()

    result = converter.from_soundcraft(False)

    assert result is False


def test_validate_accepts_true():
    converter = MuteConverter()

    assert converter.validate(True) is True


def test_validate_accepts_false():
    converter = MuteConverter()

    assert converter.validate(False) is True


def test_validate_rejects_integer():
    converter = MuteConverter()

    assert converter.validate(1) is False
    assert converter.validate(0) is False


def test_validate_rejects_string():
    converter = MuteConverter()

    assert converter.validate("True") is False


def test_validate_rejects_none():
    converter = MuteConverter()

    assert converter.validate(None) is False


def test_validate_rejects_list():
    converter = MuteConverter()

    assert converter.validate([True]) is False


def test_conversion_round_trip():
    converter = MuteConverter()

    original = True

    converted = converter.to_soundcraft(original)
    restored = converter.from_soundcraft(converted)

    assert restored is original


def test_repr():
    converter = MuteConverter()

    assert repr(converter) == "MuteConverter()"
