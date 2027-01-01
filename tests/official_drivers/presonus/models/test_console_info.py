"""
Audio Copilot

Official Driver Plugin
PreSonus

Console information model tests.
"""

from src.official_drivers.presonus.models.console_info import (
    ConsoleInfo,
)


def test_default_manufacturer() -> None:
    """
    Deve iniciar com fabricante vazio.
    """

    console = ConsoleInfo()

    assert console.manufacturer == ""


def test_default_family() -> None:
    """
    Deve iniciar com família vazia.
    """

    console = ConsoleInfo()

    assert console.family == ""


def test_default_model() -> None:
    """
    Deve iniciar com modelo vazio.
    """

    console = ConsoleInfo()

    assert console.model == ""


def test_manufacturer_name() -> None:
    """
    Deve retornar o fabricante.
    """

    console = ConsoleInfo(manufacturer="PreSonus")

    assert console.manufacturer_name() == "PreSonus"


def test_family_name() -> None:
    """
    Deve retornar a família.
    """

    console = ConsoleInfo(family="StudioLive Series")

    assert console.family_name() == "StudioLive Series"


def test_model_name() -> None:
    """
    Deve retornar o modelo.
    """

    console = ConsoleInfo(model="Series III")

    assert console.model_name() == "Series III"


def test_repr() -> None:
    """
    Deve gerar representação textual da classe.
    """

    console = ConsoleInfo()

    assert repr(console) == (
        "ConsoleInfo("
        "manufacturer='', "
        "family='', "
        "model='')"
    )

