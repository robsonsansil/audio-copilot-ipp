"""
Tests for Roland console information model.
"""

from src.official_drivers.roland.models.console_info import (
    ConsoleInfo,
)


def test_default_values() -> None:
    """
    Deve criar a estrutura com valores padrão.
    """

    info = ConsoleInfo()

    assert info.manufacturer == ""
    assert info.family == ""
    assert info.model == ""


def test_constructor_values() -> None:
    """
    Deve armazenar corretamente os valores informados.
    """

    info = ConsoleInfo(
        manufacturer="Roland",
        family="V-Mixing Series",
        model="M-480",
    )

    assert info.manufacturer == "Roland"
    assert info.family == "V-Mixing Series"
    assert info.model == "M-480"


def test_manufacturer_name() -> None:
    """
    Deve retornar o fabricante.
    """

    info = ConsoleInfo(manufacturer="Roland")

    assert info.manufacturer_name() == "Roland"


def test_family_name() -> None:
    """
    Deve retornar a família.
    """

    info = ConsoleInfo(family="V-Mixing Series")

    assert info.family_name() == "V-Mixing Series"


def test_model_name() -> None:
    """
    Deve retornar o modelo.
    """

    info = ConsoleInfo(model="M-300")

    assert info.model_name() == "M-300"


def test_repr() -> None:
    """
    Deve retornar a representação textual da classe.
    """

    info = ConsoleInfo(
        manufacturer="Roland",
        family="V-Mixing Series",
        model="M-200i",
    )

    assert repr(info) == (
        "ConsoleInfo("
        "manufacturer='Roland', "
        "family='V-Mixing Series', "
        "model='M-200i')"
    )

