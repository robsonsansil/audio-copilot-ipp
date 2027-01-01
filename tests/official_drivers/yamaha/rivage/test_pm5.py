"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for PM5 console.
"""

from src.official_drivers.yamaha.rivage.pm5 import (
    PM5,
)


def test_should_create_pm5() -> None:
    """
    Deve criar uma instÃ¢ncia da PM5.
    """

    console = PM5()

    assert console is not None


def test_should_return_correct_manufacturer() -> None:
    """
    Deve retornar o fabricante correto.
    """

    console = PM5()

    assert console.manufacturer == "Yamaha"


def test_should_return_correct_family() -> None:
    """
    Deve retornar a famÃ­lia correta.
    """

    console = PM5()

    assert console.family == "Rivage PM Series"
    assert console.family_name() == "Rivage PM Series"


def test_should_return_correct_model() -> None:
    """
    Deve retornar o modelo correto.
    """

    console = PM5()

    assert console.model == "PM5"
    assert console.model_name() == "PM5"


def test_should_support_model() -> None:
    """
    Deve indicar que o modelo Ã© suportado.
    """

    console = PM5()

    assert console.supports_model() is True


def test_should_not_support_dante_initially() -> None:
    """
    Inicialmente não deve suportar Dante.
    """

    console = PM5()

    assert console.supports_dante() is False


def test_should_not_support_remote_control_initially() -> None:
    """
    Inicialmente não deve suportar controle remoto.
    """

    console = PM5()

    assert console.supports_remote_control() is False


def test_repr_should_contain_main_information() -> None:
    """
    __repr__ deve conter as principais informaÃ§Ãµes.
    """

    console = PM5()

    representation = repr(console)

    assert "PM5" in representation
    assert "Yamaha" in representation
    assert "Rivage PM Series" in representation

