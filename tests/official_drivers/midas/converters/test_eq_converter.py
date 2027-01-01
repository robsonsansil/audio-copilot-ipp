"""
Audio Copilot

Official Driver Plugin
Midas

EQ converter tests.
"""

from src.official_drivers.midas.converters.eq_converter import (
    MidasEqConverter,
)


def test_to_console_minimum() -> None:
    """
    Deve converter 0.0 para o ganho mínimo.
    """

    converter = MidasEqConverter()

    assert converter.to_console(0.0) == -15.0


def test_to_console_maximum() -> None:
    """
    Deve converter 1.0 para o ganho máximo.
    """

    converter = MidasEqConverter()

    assert converter.to_console(1.0) == 15.0


def test_to_console_middle() -> None:
    """
    Deve converter 0.5 para 0 dB.
    """

    converter = MidasEqConverter()

    assert converter.to_console(0.5) == 0.0


def test_from_console_minimum() -> None:
    """
    Deve converter o ganho mínimo para 0.0.
    """

    converter = MidasEqConverter()

    assert converter.from_console(-15.0) == 0.0


def test_from_console_maximum() -> None:
    """
    Deve converter o ganho máximo para 1.0.
    """

    converter = MidasEqConverter()

    assert converter.from_console(15.0) == 1.0


def test_from_console_middle() -> None:
    """
    Deve converter 0 dB para 0.5.
    """

    converter = MidasEqConverter()

    assert converter.from_console(0.0) == 0.5


def test_clamp_below_minimum() -> None:
    """
    Deve limitar valores abaixo do mínimo.
    """

    converter = MidasEqConverter()

    assert converter.clamp(-20.0) == -15.0


def test_clamp_above_maximum() -> None:
    """
    Deve limitar valores acima do máximo.
    """

    converter = MidasEqConverter()

    assert converter.clamp(20.0) == 15.0


def test_clamp_inside_range() -> None:
    """
    Deve manter valores válidos.
    """

    converter = MidasEqConverter()

    assert converter.clamp(8.0) == 8.0


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    converter = MidasEqConverter()

    representation = repr(converter)

    assert "MidasEqConverter" in representation
    assert "minimum_gain=-15.0" in representation
    assert "maximum_gain=15.0" in representation
