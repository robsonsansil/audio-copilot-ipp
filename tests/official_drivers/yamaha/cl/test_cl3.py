"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for CL3 console.
"""

from src.official_drivers.yamaha.cl.cl3 import (
    CL3,
)


def test_should_create_cl3() -> None:
    """
    Deve criar uma instÃ¢ncia da CL3.
    """

    console = CL3()

    assert console is not None


def test_should_return_correct_manufacturer() -> None:
    """
    Deve retornar o fabricante correto.
    """

    console = CL3()

    assert console.manufacturer == "Yamaha"


def test_should_return_correct_family() -> None:
    """
    Deve retornar a famÃ­lia correta.
    """

    console = CL3()

    assert console.family == "CL Series"
    assert console.family_name() == "CL Series"


def test_should_return_correct_model() -> None:
    """
    Deve retornar o modelo correto.
    """

    console = CL3()

    assert console.model == "CL3"
    assert console.model_name() == "CL3"


def test_should_support_model() -> None:
    """
    Deve indicar que o modelo Ã© suportado.
    """

    console = CL3()

    assert console.supports_model() is True


def test_should_not_support_dante_initially() -> None:
    """
    Inicialmente não deve suportar Dante.
    """

    console = CL3()

    assert console.supports_dante() is False


def test_should_not_support_remote_control_initially() -> None:
    """
    Inicialmente não deve suportar controle remoto.
    """

    console = CL3()

    assert console.supports_remote_control() is False


def test_repr_should_contain_main_information() -> None:
    """
    __repr__ deve conter as principais informaÃ§Ãµes.
    """

    console = CL3()

    representation = repr(console)

    assert "CL3" in representation
    assert "Yamaha" in representation
    assert "CL Series" in representation

