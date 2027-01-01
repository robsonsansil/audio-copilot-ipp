"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for TF5 console.
"""

from src.official_drivers.yamaha.tf.tf5 import (
    TF5,
)


def test_should_create_tf5() -> None:
    """
    Deve criar uma instÃ¢ncia da TF5.
    """

    console = TF5()

    assert console is not None


def test_should_return_correct_manufacturer() -> None:
    """
    Deve retornar o fabricante correto.
    """

    console = TF5()

    assert console.manufacturer == "Yamaha"


def test_should_return_correct_family() -> None:
    """
    Deve retornar a famÃ­lia correta.
    """

    console = TF5()

    assert console.family == "TF Series"
    assert console.family_name() == "TF Series"


def test_should_return_correct_model() -> None:
    """
    Deve retornar o modelo correto.
    """

    console = TF5()

    assert console.model == "TF5"
    assert console.model_name() == "TF5"


def test_should_support_model() -> None:
    """
    Deve indicar que o modelo Ã© suportado.
    """

    console = TF5()

    assert console.supports_model() is True


def test_should_not_support_dante_initially() -> None:
    """
    Inicialmente não deve suportar Dante.
    """

    console = TF5()

    assert console.supports_dante() is False


def test_should_not_support_remote_control_initially() -> None:
    """
    Inicialmente não deve suportar controle remoto.
    """

    console = TF5()

    assert console.supports_remote_control() is False


def test_repr_should_contain_main_information() -> None:
    """
    __repr__ deve conter as principais informaÃ§Ãµes.
    """

    console = TF5()

    representation = repr(console)

    assert "TF5" in representation
    assert "Yamaha" in representation
    assert "TF Series" in representation

