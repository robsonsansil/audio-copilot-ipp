"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Pan converter.
"""

from src.official_drivers.behringer.converters.pan_converter import (
    BehringerPanConverter,
)


def test_default_values() -> None:
    """
    Deve criar o conversor com os valores padrão.
    """

    converter = BehringerPanConverter()

    assert converter.minimum_pan == -100.0
    assert converter.maximum_pan == 100.0
    assert converter.center_pan == 0.0


def test_to_native_returns_same_value() -> None:
    """
    Deve converter um PAN válido para o formato nativo.
    """

    converter = BehringerPanConverter()

    assert converter.to_native(50.0) == 50.0
    assert converter.to_native(-25.5) == -25.5


def test_from_native_returns_same_value() -> None:
    """
    Deve converter um PAN nativo para o formato interno.
    """

    converter = BehringerPanConverter()

    assert converter.from_native(80.0) == 80.0
    assert converter.from_native(0.0) == 0.0


def test_clamp_limits_minimum_value() -> None:
    """
    Deve limitar valores abaixo do mínimo permitido.
    """

    converter = BehringerPanConverter()

    assert converter.clamp(-120.0) == -100.0


def test_clamp_limits_maximum_value() -> None:
    """
    Deve limitar valores acima do máximo permitido.
    """

    converter = BehringerPanConverter()

    assert converter.clamp(120.0) == 100.0


def test_clamp_keeps_valid_value() -> None:
    """
    Deve manter valores dentro da faixa permitida.
    """

    converter = BehringerPanConverter()

    assert converter.clamp(37.5) == 37.5


def test_is_valid_returns_true_inside_range() -> None:
    """
    Deve considerar válidos valores dentro da faixa.
    """

    converter = BehringerPanConverter()

    assert converter.is_valid(-100.0)
    assert converter.is_valid(0.0)
    assert converter.is_valid(100.0)


def test_is_valid_returns_false_outside_range() -> None:
    """
    Deve considerar inválidos valores fora da faixa.
    """

    converter = BehringerPanConverter()

    assert not converter.is_valid(-100.1)
    assert not converter.is_valid(100.1)


def test_is_center_returns_true_only_for_center() -> None:
    """
    Deve identificar corretamente quando o PAN está
    centralizado.
    """

    converter = BehringerPanConverter()

    assert converter.is_center(0.0)
    assert not converter.is_center(-10.0)
    assert not converter.is_center(10.0)
