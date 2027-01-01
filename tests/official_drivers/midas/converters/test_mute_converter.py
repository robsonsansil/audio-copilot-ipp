"""
Tests for Midas mute converter.
"""

from src.official_drivers.midas.converters.mute_converter import (
    MidasMuteConverter,
)


def test_to_console_muted() -> None:
    """
    Deve converter True para o valor de mute.
    """

    converter = MidasMuteConverter()

    assert converter.to_console(True) == 1


def test_to_console_unmuted() -> None:
    """
    Deve converter False para o valor de não mute.
    """

    converter = MidasMuteConverter()

    assert converter.to_console(False) == 0


def test_from_console_muted() -> None:
    """
    Deve converter o valor de mute para True.
    """

    converter = MidasMuteConverter()

    assert converter.from_console(1) is True


def test_from_console_unmuted() -> None:
    """
    Deve converter o valor de não mute para False.
    """

    converter = MidasMuteConverter()

    assert converter.from_console(0) is False


def test_from_console_unknown_value() -> None:
    """
    Deve considerar valores desconhecidos como não mute.
    """

    converter = MidasMuteConverter()

    assert converter.from_console(2) is False


def test_toggle_from_muted() -> None:
    """
    Deve inverter o estado de mute para não mute.
    """

    converter = MidasMuteConverter()

    assert converter.toggle(True) is False


def test_toggle_from_unmuted() -> None:
    """
    Deve inverter o estado de não mute para mute.
    """

    converter = MidasMuteConverter()

    assert converter.toggle(False) is True


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    converter = MidasMuteConverter()

    text = repr(converter)

    assert "MidasMuteConverter" in text
    assert "muted_value=1" in text
    assert "unmuted_value=0" in text
