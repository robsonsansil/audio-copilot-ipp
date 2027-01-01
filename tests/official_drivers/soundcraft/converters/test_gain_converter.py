"""
Tests for Gain Converter.
"""

from src.official_drivers.soundcraft.converters.gain_converter import (
    GainConverter,
)


def test_create_gain_converter():
    converter = GainConverter()

    assert isinstance(converter, GainConverter)


def test_to_soundcraft_with_int():
    converter = GainConverter()

    result = converter.to_soundcraft(10)

    assert result == 10.0
    assert isinstance(result, float)


def test_to_soundcraft_with_float():
    converter = GainConverter()

    result = converter.to_soundcraft(12.5)

    assert result == 12.5
    assert isinstance(result, float)


def test_from_soundcraft_with_int():
    converter = GainConverter()

    result = converter.from_soundcraft(20)

    assert result == 20.0
    assert isinstance(result, float)


def test_from_soundcraft_with_float():
    converter = GainConverter()

    result = converter.from_soundcraft(-18.75)

    assert result == -18.75
    assert isinstance(result, float)


def test_validate_accepts_int():
    converter = GainConverter()

    assert converter.validate(15) is True


def test_validate_accepts_float():
    converter = GainConverter()

    assert converter.validate(15.5) is True


def test_validate_accepts_negative_value():
    converter = GainConverter()

    assert converter.validate(-30.0) is True


def test_validate_rejects_string():
    converter = GainConverter()

    assert converter.validate("10") is False


def test_validate_rejects_none():
    converter = GainConverter()

    assert converter.validate(None) is False


def test_validate_rejects_list():
    converter = GainConverter()

    assert converter.validate([10]) is False


def test_conversion_round_trip():
    converter = GainConverter()

    original = -12.5

    converted = converter.to_soundcraft(original)
    restored = converter.from_soundcraft(converted)

    assert restored == original


def test_repr():
    converter = GainConverter()

    assert repr(converter) == "GainConverter()"
