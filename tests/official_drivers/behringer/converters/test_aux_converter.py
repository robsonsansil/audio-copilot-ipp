"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Aux converter.
"""

from src.official_drivers.behringer.converters.aux_converter import (
    BehringerAuxConverter,
)


def test_default_values() -> None:
    """
    Deve criar o conversor com os valores padrão.
    """

    converter = BehringerAuxConverter()

    assert converter.minimum_level == float("-inf")
    assert converter.maximum_level == 10.0
    assert converter.default_level == 0.0


def test_to_native_returns_same_value() -> None:
    """
    Deve converter um nível válido para o formato nativo.
    """

    converter = BehringerAuxConverter()

    assert converter.to_native(5.0) == 5.0
    assert converter.to_native(-20.0) == -20.0


def test_from_native_returns_same_value() -> None:
    """
    Deve converter um nível nativo para o formato interno.
    """

    converter = BehringerAuxConverter()

    assert converter.from_native(7.5) == 7.5
    assert converter.from_native(-40.0) == -40.0


def test_clamp_limits_maximum_value() -> None:
    """
    Deve limitar valores acima do máximo permitido.
    """

    converter = BehringerAuxConverter()

    assert converter.clamp(20.0) == 10.0


def test_clamp_keeps_valid_value() -> None:
    """
    Deve manter valores dentro da faixa permitida.
    """

    converter = BehringerAuxConverter()

    assert converter.clamp(0.0) == 0.0
    assert converter.clamp(-80.0) == -80.0


def test_is_valid_returns_true_inside_range() -> None:
    """
    Deve considerar válidos valores dentro da faixa.
    """

    converter = BehringerAuxConverter()

    assert converter.is_valid(10.0)
    assert converter.is_valid(0.0)
    assert converter.is_valid(-90.0)


def test_is_valid_returns_false_above_maximum() -> None:
    """
    Deve considerar inválidos valores acima do máximo.
    """

    converter = BehringerAuxConverter()

    assert not converter.is_valid(10.1)
    assert not converter.is_valid(25.0)
