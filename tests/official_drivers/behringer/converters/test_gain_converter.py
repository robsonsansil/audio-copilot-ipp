"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Gain converter.
"""

from src.official_drivers.behringer.converters.gain_converter import (
    BehringerGainConverter,
)


def test_default_values() -> None:
    """
    Deve criar o conversor com os valores padrão.
    """

    converter = BehringerGainConverter()

    assert converter.minimum_gain == -12.0
    assert converter.maximum_gain == 60.0
    assert converter.default_gain == 0.0


def test_to_native_returns_same_value() -> None:
    """
    Deve converter um ganho válido para o formato nativo.
    """

    converter = BehringerGainConverter()

    assert converter.to_native(10.0) == 10.0
    assert converter.to_native(-5.5) == -5.5


def test_from_native_returns_same_value() -> None:
    """
    Deve converter um ganho nativo para o formato interno.
    """

    converter = BehringerGainConverter()

    assert converter.from_native(20.0) == 20.0
    assert converter.from_native(0.0) == 0.0


def test_clamp_limits_minimum_value() -> None:
    """
    Deve limitar valores abaixo do mínimo permitido.
    """

    converter = BehringerGainConverter()

    assert converter.clamp(-20.0) == -12.0


def test_clamp_limits_maximum_value() -> None:
    """
    Deve limitar valores acima do máximo permitido.
    """

    converter = BehringerGainConverter()

    assert converter.clamp(80.0) == 60.0


def test_clamp_keeps_valid_value() -> None:
    """
    Deve manter valores dentro da faixa permitida.
    """

    converter = BehringerGainConverter()

    assert converter.clamp(35.0) == 35.0


def test_is_valid_returns_true_inside_range() -> None:
    """
    Deve considerar válidos valores dentro da faixa.
    """

    converter = BehringerGainConverter()

    assert converter.is_valid(-12.0)
    assert converter.is_valid(0.0)
    assert converter.is_valid(60.0)


def test_is_valid_returns_false_outside_range() -> None:
    """
    Deve considerar inválidos valores fora da faixa.
    """

    converter = BehringerGainConverter()

    assert not converter.is_valid(-12.1)
    assert not converter.is_valid(60.1)
