"""
Audio Copilot

Official Driver Plugin
Midas

Aux converter tests.
"""

from src.official_drivers.midas.converters.aux_converter import (
    MidasAuxConverter,
)


def test_to_console_minimum() -> None:
    """
    Deve converter 0.0 para o nível mínimo.
    """

    converter = MidasAuxConverter()

    assert converter.to_console(0.0) == -90.0


def test_to_console_maximum() -> None:
    """
    Deve converter 1.0 para o nível máximo.
    """

    converter = MidasAuxConverter()

    assert converter.to_console(1.0) == 10.0


def test_to_console_middle() -> None:
    """
    Deve converter 0.5 para -40 dB.
    """

    converter = MidasAuxConverter()

    assert converter.to_console(0.5) == -40.0


def test_from_console_minimum() -> None:
    """
    Deve converter o nível mínimo para 0.0.
    """

    converter = MidasAuxConverter()

    assert converter.from_console(-90.0) == 0.0


def test_from_console_maximum() -> None:
    """
    Deve converter o nível máximo para 1.0.
    """

    converter = MidasAuxConverter()

    assert converter.from_console(10.0) == 1.0


def test_from_console_middle() -> None:
    """
    Deve converter -40 dB para 0.5.
    """

    converter = MidasAuxConverter()

    assert converter.from_console(-40.0) == 0.5


def test_clamp_below_minimum() -> None:
    """
    Deve limitar valores abaixo do mínimo.
    """

    converter = MidasAuxConverter()

    assert converter.clamp(-100.0) == -90.0


def test_clamp_above_maximum() -> None:
    """
    Deve limitar valores acima do máximo.
    """

    converter = MidasAuxConverter()

    assert converter.clamp(20.0) == 10.0


def test_clamp_inside_range() -> None:
    """
    Deve manter valores dentro do intervalo.
    """

    converter = MidasAuxConverter()

    assert converter.clamp(-20.0) == -20.0


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    converter = MidasAuxConverter()

    representation = repr(converter)

    assert "MidasAuxConverter" in representation
    assert "minimum_level=-90.0" in representation
    assert "maximum_level=10.0" in representation
