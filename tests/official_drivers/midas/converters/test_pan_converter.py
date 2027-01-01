"""
Audio Copilot

Official Driver Plugin
Midas

Pan converter tests.
"""

from src.official_drivers.midas.converters.pan_converter import (
    MidasPanConverter,
)


def test_to_console_minimum() -> None:
    """
    Deve converter 0.0 para o panorama mínimo.
    """

    converter = MidasPanConverter()

    assert converter.to_console(0.0) == -100.0


def test_to_console_maximum() -> None:
    """
    Deve converter 1.0 para o panorama máximo.
    """

    converter = MidasPanConverter()

    assert converter.to_console(1.0) == 100.0


def test_to_console_center() -> None:
    """
    Deve converter 0.5 para o centro do panorama.
    """

    converter = MidasPanConverter()

    assert converter.to_console(0.5) == 0.0


def test_from_console_minimum() -> None:
    """
    Deve converter o panorama mínimo para 0.0.
    """

    converter = MidasPanConverter()

    assert converter.from_console(-100.0) == 0.0


def test_from_console_maximum() -> None:
    """
    Deve converter o panorama máximo para 1.0.
    """

    converter = MidasPanConverter()

    assert converter.from_console(100.0) == 1.0


def test_from_console_center() -> None:
    """
    Deve converter o panorama central para 0.5.
    """

    converter = MidasPanConverter()

    assert converter.from_console(0.0) == 0.5


def test_clamp_below_minimum() -> None:
    """
    Deve limitar valores abaixo do mínimo.
    """

    converter = MidasPanConverter()

    assert converter.clamp(-120.0) == -100.0


def test_clamp_above_maximum() -> None:
    """
    Deve limitar valores acima do máximo.
    """

    converter = MidasPanConverter()

    assert converter.clamp(120.0) == 100.0


def test_clamp_inside_range() -> None:
    """
    Deve manter valores dentro do intervalo.
    """

    converter = MidasPanConverter()

    assert converter.clamp(25.0) == 25.0


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    converter = MidasPanConverter()

    representation = repr(converter)

    assert "MidasPanConverter" in representation
    assert "minimum_pan=-100.0" in representation
    assert "maximum_pan=100.0" in representation
