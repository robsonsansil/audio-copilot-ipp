"""
Audio Copilot

Official Driver Plugin
Mackie

Console information model tests.
"""

from src.official_drivers.mackie.models.console_info import (
    ConsoleInfo,
)


def test_default_values() -> None:
    """
    Deve inicializar os valores padrão corretamente.
    """

    info = ConsoleInfo()

    assert info.manufacturer == ""
    assert info.family == ""
    assert info.model == ""


def test_manufacturer_name() -> None:
    """
    Deve retornar o fabricante.
    """

    info = ConsoleInfo(manufacturer="Mackie")

    assert info.manufacturer_name() == "Mackie"


def test_family_name() -> None:
    """
    Deve retornar a família.
    """

    info = ConsoleInfo(family="DL Series")

    assert info.family_name() == "DL Series"


def test_model_name() -> None:
    """
    Deve retornar o modelo.
    """

    info = ConsoleInfo(model="DL32S")

    assert info.model_name() == "DL32S"


def test_repr() -> None:
    """
    Deve gerar a representação textual corretamente.
    """

    info = ConsoleInfo(
        manufacturer="Mackie",
        family="DL Series",
        model="DL32S",
    )

    assert repr(info) == (
        "ConsoleInfo("
        "manufacturer='Mackie', "
        "family='DL Series', "
        "model='DL32S')"
    )

