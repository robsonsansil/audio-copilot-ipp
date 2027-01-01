"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for QL5 console.
"""

from src.official_drivers.yamaha.ql.ql5 import (
    QL5,
)


def test_should_create_ql5() -> None:
    """
    Deve criar uma instÃ¢ncia da QL5.
    """

    console = QL5()

    assert console is not None


def test_should_return_correct_manufacturer() -> None:
    """
    Deve retornar o fabricante correto.
    """

    console = QL5()

    assert console.manufacturer == "Yamaha"


def test_should_return_correct_family() -> None:
    """
    Deve retornar a famÃ­lia correta.
    """

    console = QL5()

    assert console.family == "QL Series"
    assert console.family_name() == "QL Series"


def test_should_return_correct_model() -> None:
    """
    Deve retornar o modelo correto.
    """

    console = QL5()

    assert console.model == "QL5"
    assert console.model_name() == "QL5"


def test_should_support_model() -> None:
    """
    Deve indicar que o modelo Ã© suportado.
    """

    console = QL5()

    assert console.supports_model() is True


def test_should_not_support_dante_initially() -> None:
    """
    Inicialmente não deve suportar Dante.
    """

    console = QL5()

    assert console.supports_dante() is False


def test_should_not_support_remote_control_initially() -> None:
    """
    Inicialmente não deve suportar controle remoto.
    """

    console = QL5()

    assert console.supports_remote_control() is False


def test_repr_should_contain_main_information() -> None:
    """
    __repr__ deve conter as principais informaÃ§Ãµes.
    """

    console = QL5()

    representation = repr(console)

    assert "QL5" in representation
    assert "Yamaha" in representation
    assert "QL Series" in representation

