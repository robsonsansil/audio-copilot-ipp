"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for EQ converter.
"""

from src.official_drivers.behringer.converters.eq_converter import (
    BehringerEQConverter,
)


def test_default_values() -> None:
    """
    Deve criar o conversor com os valores padrão.
    """

    converter = BehringerEQConverter()

    assert converter.minimum_gain == -15.0
    assert converter.maximum_gain == 15.0
    assert converter.default_gain == 0.0


def test_to_native_returns_same_value() -> None:
    """
    Deve converter um ganho válido para o formato nativo.
    """

    converter = BehringerEQConverter()

    assert converter.to_native(10.0) == 10.0
    assert converter.to_native(-5.0) == -5.0


def test_from_native_returns_same_value() -> None:
    """
    Deve converter um ganho nativo para o formato interno.
    """

    converter = BehringerEQConverter()

    assert converter.from_native(7.5) == 7.5
    assert converter.from_native(0.0) == 0.0


def test_clamp_limits_minimum_value() -> None:
    """
    Deve limitar valores abaixo do mínimo permitido.
    """

    converter = BehringerEQConverter()

    assert converter.clamp(-20.0) == -15.0


def test_clamp_limits_maximum_value() -> None:
    """
    Deve limitar valores acima do máximo permitido.
    """

    converter = BehringerEQConverter()

    assert converter.clamp(20.0) == 15.0


def test_clamp_keeps_valid_value() -> None:
    """
    Deve manter valores dentro da faixa permitida.
    """

    converter = BehringerEQConverter()

    assert converter.clamp(3.5) == 3.5


def test_is_valid_returns_true_inside_range() -> None:
    """
    Deve considerar válidos valores dentro da faixa.
    """

    converter = BehringerEQConverter()

    assert converter.is_valid(-15.0)
    assert converter.is_valid(0.0)
    assert converter.is_valid(15.0)


def test_is_valid_returns_false_outside_range() -> None:
    """
    Deve considerar inválidos valores fora da faixa.
    """

    converter = BehringerEQConverter()

    assert not converter.is_valid(-15.1)
    assert not converter.is_valid(15.1)
