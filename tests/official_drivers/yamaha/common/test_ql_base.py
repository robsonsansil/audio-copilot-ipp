"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for QL Series base.
"""

from src.official_drivers.yamaha.common.ql_base import (
    QLBase,
)


def test_should_create_ql_base() -> None:
    """
    Deve criar uma instÃ¢ncia da classe base.
    """

    base = QLBase()

    assert base is not None


def test_should_return_correct_manufacturer() -> None:
    """
    Deve retornar o fabricante correto.
    """

    base = QLBase()

    assert base.manufacturer == "Yamaha"


def test_should_return_correct_family() -> None:
    """
    Deve retornar a famÃ­lia correta.
    """

    base = QLBase()

    assert base.family == "QL Series"
    assert base.family_name() == "QL Series"


def test_should_not_support_dante_initially() -> None:
    """
    Inicialmente não deve suportar Dante.
    """

    base = QLBase()

    assert base.supports_dante() is False


def test_should_not_support_remote_control_initially() -> None:
    """
    Inicialmente não deve suportar controle remoto.
    """

    base = QLBase()

    assert base.supports_remote_control() is False


def test_repr_should_contain_main_information() -> None:
    """
    __repr__ deve conter as principais informaÃ§Ãµes.
    """

    base = QLBase()

    representation = repr(base)

    assert "Yamaha" in representation
    assert "QL Series" in representation
    assert "QLBase" in representation

