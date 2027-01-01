"""
Tests for Midas gain converter.
"""

import pytest

from src.official_drivers.midas.converters.gain_converter import (
    MidasGainConverter,
)


def test_to_console_minimum() -> None:
    """
    Deve converter 0.0 para o ganho mínimo.
    """

    converter = MidasGainConverter()

    assert converter.to_console(0.0) == -12.0


def test_to_console_maximum() -> None:
    """
    Deve converter 1.0 para o ganho máximo.
    """

    converter = MidasGainConverter()

    assert converter.to_console(1.0) == 60.0


def test_to_console_middle() -> None:
    """
    Deve converter corretamente um valor intermediário.
    """

    converter = MidasGainConverter()

    assert converter.to_console(0.5) == 24.0


def test_to_console_clamps_values() -> None:
    """
    Deve limitar valores fora do intervalo normalizado.
    """

    converter = MidasGainConverter()

    assert converter.to_console(-1.0) == -12.0
    assert converter.to_console(2.0) == 60.0


def test_from_console_minimum() -> None:
    """
    Deve converter o ganho mínimo para 0.0.
    """

    converter = MidasGainConverter()

    assert converter.from_console(-12.0) == 0.0


def test_from_console_maximum() -> None:
    """
    Deve converter o ganho máximo para 1.0.
    """

    converter = MidasGainConverter()

    assert converter.from_console(60.0) == 1.0


def test_from_console_middle() -> None:
    """
    Deve converter corretamente um ganho intermediário.
    """

    converter = MidasGainConverter()

    assert converter.from_console(24.0) == pytest.approx(0.5)


def test_from_console_clamps_values() -> None:
    """
    Deve limitar ganhos fora do intervalo suportado.
    """

    converter = MidasGainConverter()

    assert converter.from_console(-20.0) == 0.0
    assert converter.from_console(100.0) == 1.0


def test_clamp() -> None:
    """
    Deve limitar o ganho ao intervalo permitido.
    """

    converter = MidasGainConverter()

    assert converter.clamp(-20.0) == -12.0
    assert converter.clamp(20.0) == 20.0
    assert converter.clamp(100.0) == 60.0


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    converter = MidasGainConverter()

    text = repr(converter)

    assert "MidasGainConverter" in text
    assert "minimum_gain=-12.0" in text
    assert "maximum_gain=60.0" in text
