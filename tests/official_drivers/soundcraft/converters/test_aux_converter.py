"""
Tests for Aux Converter.
"""

from src.official_drivers.soundcraft.converters.aux_converter import (
    AuxConverter,
)


def test_create_aux_converter():
    converter = AuxConverter()

    assert isinstance(converter, AuxConverter)


def test_to_soundcraft_with_int():
    converter = AuxConverter()

    result = converter.to_soundcraft(10)

    assert result == 10.0
    assert isinstance(result, float)


def test_to_soundcraft_with_float():
    converter = AuxConverter()

    result = converter.to_soundcraft(-6.5)

    assert result == -6.5
    assert isinstance(result, float)


def test_from_soundcraft_with_int():
    converter = AuxConverter()

    result = converter.from_soundcraft(20)

    assert result == 20.0
    assert isinstance(result, float)


def test_from_soundcraft_with_float():
    converter = AuxConverter()

    result = converter.from_soundcraft(2.75)

    assert result == 2.75
    assert isinstance(result, float)


def test_validate_accepts_int():
    converter = AuxConverter()

    assert converter.validate(5) is True


def test_validate_accepts_float():
    converter = AuxConverter()

    assert converter.validate(-12.25) is True


def test_validate_accepts_zero():
    converter = AuxConverter()

    assert converter.validate(0) is True


def test_validate_rejects_string():
    converter = AuxConverter()

    assert converter.validate("5") is False


def test_validate_rejects_none():
    converter = AuxConverter()

    assert converter.validate(None) is False


def test_validate_rejects_list():
    converter = AuxConverter()

    assert converter.validate([1.0]) is False


def test_conversion_round_trip():
    converter = AuxConverter()

    original = -8.75

    converted = converter.to_soundcraft(original)
    restored = converter.from_soundcraft(converted)

    assert restored == original


def test_repr():
    converter = AuxConverter()

    assert repr(converter) == "AuxConverter()"
