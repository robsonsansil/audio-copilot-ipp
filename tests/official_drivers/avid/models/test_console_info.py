"""
Audio Copilot

Official Driver Plugin
Avid

Tests for console information model.
"""

from src.official_drivers.avid.models.console_info import (
    ConsoleInfo,
)


def test_default_manufacturer() -> None:
    """
    Deve iniciar com fabricante vazio.
    """

    info = ConsoleInfo()

    assert info.manufacturer == ""


def test_default_family() -> None:
    """
    Deve iniciar com família vazia.
    """

    info = ConsoleInfo()

    assert info.family == ""


def test_default_model() -> None:
    """
    Deve iniciar com modelo vazio.
    """

    info = ConsoleInfo()

    assert info.model == ""


def test_manufacturer_name() -> None:
    """
    Deve retornar o fabricante informado.
    """

    info = ConsoleInfo(
        manufacturer="Avid",
    )

    assert info.manufacturer_name() == "Avid"


def test_family_name() -> None:
    """
    Deve retornar a família informada.
    """

    info = ConsoleInfo(
        family="VENUE Series",
    )

    assert info.family_name() == "VENUE Series"


def test_model_name() -> None:
    """
    Deve retornar o modelo informado.
    """

    info = ConsoleInfo(
        model="S6L",
    )

    assert info.model_name() == "S6L"


def test_repr() -> None:
    """
    Deve gerar a representação textual correta.
    """

    info = ConsoleInfo(
        manufacturer="Avid",
        family="VENUE Series",
        model="S6L",
    )

    assert repr(info) == (
        "ConsoleInfo("
        "manufacturer='Avid', "
        "family='VENUE Series', "
        "model='S6L')"
    )

