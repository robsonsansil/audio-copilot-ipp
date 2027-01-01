"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for CL Series base.
"""

from src.official_drivers.yamaha.common.cl_base import (
    CLBase,
)


def test_should_create_cl_base() -> None:
    """
    Deve criar uma instÃ¢ncia da classe base.
    """

    base = CLBase()

    assert base is not None


def test_should_return_correct_manufacturer() -> None:
    """
    Deve retornar o fabricante correto.
    """

    base = CLBase()

    assert base.manufacturer == "Yamaha"


def test_should_return_correct_family() -> None:
    """
    Deve retornar a famÃ­lia correta.
    """

    base = CLBase()

    assert base.family == "CL Series"
    assert base.family_name() == "CL Series"


def test_should_not_support_dante_initially() -> None:
    """
    Inicialmente não deve suportar Dante.
    """

    base = CLBase()

    assert base.supports_dante() is False


def test_should_not_support_remote_control_initially() -> None:
    """
    Inicialmente não deve suportar controle remoto.
    """

    base = CLBase()

    assert base.supports_remote_control() is False


def test_repr_should_contain_main_information() -> None:
    """
    __repr__ deve conter as principais informaÃ§Ãµes.
    """

    base = CLBase()

    representation = repr(base)

    assert "CLBase" in representation
    assert "Yamaha" in representation
    assert "CL Series" in representation

