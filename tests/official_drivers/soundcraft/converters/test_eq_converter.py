"""
Tests for EQ Converter.
"""

from src.official_drivers.soundcraft.converters.eq_converter import (
    EQConverter,
)


def test_create_eq_converter():
    converter = EQConverter()

    assert isinstance(converter, EQConverter)


def test_to_soundcraft_with_int():
    converter = EQConverter()

    result = converter.to_soundcraft(6)

    assert result == 6.0
    assert isinstance(result, float)


def test_to_soundcraft_with_float():
    converter = EQConverter()

    result = converter.to_soundcraft(-3.5)

    assert result == -3.5
    assert isinstance(result, float)


def test_from_soundcraft_with_int():
    converter = EQConverter()

    result = converter.from_soundcraft(12)

    assert result == 12.0
    assert isinstance(result, float)


def test_from_soundcraft_with_float():
    converter = EQConverter()

    result = converter.from_soundcraft(1.75)

    assert result == 1.75
    assert isinstance(result, float)


def test_validate_accepts_int():
    converter = EQConverter()

    assert converter.validate(10) is True


def test_validate_accepts_float():
    converter = EQConverter()

    assert converter.validate(-7.25) is True


def test_validate_accepts_zero():
    converter = EQConverter()

    assert converter.validate(0) is True


def test_validate_rejects_string():
    converter = EQConverter()

    assert converter.validate("3.5") is False


def test_validate_rejects_none():
    converter = EQConverter()

    assert converter.validate(None) is False


def test_validate_rejects_list():
    converter = EQConverter()

    assert converter.validate([1.0]) is False


def test_conversion_round_trip():
    converter = EQConverter()

    original = -9.75

    converted = converter.to_soundcraft(original)
    restored = converter.from_soundcraft(converted)

    assert restored == original


def test_repr():
    converter = EQConverter()

    assert repr(converter) == "EQConverter()"
