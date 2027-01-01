"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for Rivage PM Series base.
"""

from src.official_drivers.yamaha.common.rivage_base import (
    RivageBase,
)


def test_should_create_rivage_base() -> None:
    """
    Deve criar uma instÃ¢ncia da classe base.
    """

    base = RivageBase()

    assert base is not None


def test_should_return_correct_manufacturer() -> None:
    """
    Deve retornar o fabricante correto.
    """

    base = RivageBase()

    assert base.manufacturer == "Yamaha"


def test_should_return_correct_family() -> None:
    """
    Deve retornar a famÃ­lia correta.
    """

    base = RivageBase()

    assert base.family == "Rivage PM Series"
    assert base.family_name() == "Rivage PM Series"


def test_should_not_support_dante_initially() -> None:
    """
    Inicialmente não deve suportar Dante.
    """

    base = RivageBase()

    assert base.supports_dante() is False


def test_should_not_support_remote_control_initially() -> None:
    """
    Inicialmente não deve suportar controle remoto.
    """

    base = RivageBase()

    assert base.supports_remote_control() is False


def test_repr_should_contain_main_information() -> None:
    """
    __repr__ deve conter as principais informaÃ§Ãµes.
    """

    base = RivageBase()

    representation = repr(base)

    assert "RivageBase" in representation
    assert "Yamaha" in representation
    assert "Rivage PM Series" in representation

