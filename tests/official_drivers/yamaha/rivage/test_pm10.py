"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for PM10 console.
"""

from src.official_drivers.yamaha.rivage.pm10 import (
    PM10,
)


def test_should_create_pm10() -> None:
    """
    Deve criar uma instÃ¢ncia da PM10.
    """

    console = PM10()

    assert console is not None


def test_should_return_correct_manufacturer() -> None:
    """
    Deve retornar o fabricante correto.
    """

    console = PM10()

    assert console.manufacturer == "Yamaha"


def test_should_return_correct_family() -> None:
    """
    Deve retornar a famÃ­lia correta.
    """

    console = PM10()

    assert console.family == "Rivage PM Series"
    assert console.family_name() == "Rivage PM Series"


def test_should_return_correct_model() -> None:
    """
    Deve retornar o modelo correto.
    """

    console = PM10()

    assert console.model == "PM10"
    assert console.model_name() == "PM10"


def test_should_support_model() -> None:
    """
    Deve indicar que o modelo Ã© suportado.
    """

    console = PM10()

    assert console.supports_model() is True


def test_should_not_support_dante_initially() -> None:
    """
    Inicialmente não deve suportar Dante.
    """

    console = PM10()

    assert console.supports_dante() is False


def test_should_not_support_remote_control_initially() -> None:
    """
    Inicialmente não deve suportar controle remoto.
    """

    console = PM10()

    assert console.supports_remote_control() is False


def test_repr_should_contain_main_information() -> None:
    """
    __repr__ deve conter as principais informaÃ§Ãµes.
    """

    console = PM10()

    representation = repr(console)

    assert "PM10" in representation
    assert "Yamaha" in representation
    assert "Rivage PM Series" in representation

