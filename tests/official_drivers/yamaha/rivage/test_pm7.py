"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for PM7 console.
"""

from src.official_drivers.yamaha.rivage.pm7 import (
    PM7,
)


def test_should_create_pm7() -> None:
    """
    Deve criar uma instÃ¢ncia da PM7.
    """

    console = PM7()

    assert console is not None


def test_should_return_correct_manufacturer() -> None:
    """
    Deve retornar o fabricante correto.
    """

    console = PM7()

    assert console.manufacturer == "Yamaha"


def test_should_return_correct_family() -> None:
    """
    Deve retornar a famÃ­lia correta.
    """

    console = PM7()

    assert console.family == "Rivage PM Series"
    assert console.family_name() == "Rivage PM Series"


def test_should_return_correct_model() -> None:
    """
    Deve retornar o modelo correto.
    """

    console = PM7()

    assert console.model == "PM7"
    assert console.model_name() == "PM7"


def test_should_support_model() -> None:
    """
    Deve indicar que o modelo Ã© suportado.
    """

    console = PM7()

    assert console.supports_model() is True


def test_should_not_support_dante_initially() -> None:
    """
    Inicialmente não deve suportar Dante.
    """

    console = PM7()

    assert console.supports_dante() is False


def test_should_not_support_remote_control_initially() -> None:
    """
    Inicialmente não deve suportar controle remoto.
    """

    console = PM7()

    assert console.supports_remote_control() is False


def test_repr_should_contain_main_information() -> None:
    """
    __repr__ deve conter as principais informaÃ§Ãµes.
    """

    console = PM7()

    representation = repr(console)

    assert "PM7" in representation
    assert "Yamaha" in representation
    assert "Rivage PM Series" in representation

