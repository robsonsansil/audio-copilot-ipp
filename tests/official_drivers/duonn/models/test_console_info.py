"""
Audio Copilot

Official Driver Plugin
Duonn

Tests for console information model.
"""

from src.official_drivers.duonn.models.console_info import (
    ConsoleInfo,
)


def test_default_values():
    """
    Verifica os valores padrão.
    """

    console = ConsoleInfo()

    assert console.manufacturer == ""
    assert console.family == ""
    assert console.model == ""


def test_manufacturer_name():
    """
    Verifica o método manufacturer_name().
    """

    console = ConsoleInfo(
        manufacturer="Duonn",
    )

    assert console.manufacturer_name() == "Duonn"


def test_family_name():
    """
    Verifica o método family_name().
    """

    console = ConsoleInfo(
        family="Atrium Series",
    )

    assert console.family_name() == "Atrium Series"


def test_model_name():
    """
    Verifica o método model_name().
    """

    console = ConsoleInfo(
        model="Atrium 32",
    )

    assert console.model_name() == "Atrium 32"


def test_repr():
    """
    Verifica a representação textual.
    """

    console = ConsoleInfo(
        manufacturer="Duonn",
        family="Atrium Series",
        model="Atrium 32",
    )

    expected = (
        "ConsoleInfo("
        "manufacturer='Duonn', "
        "family='Atrium Series', "
        "model='Atrium 32')"
    )

    assert repr(console) == expected

