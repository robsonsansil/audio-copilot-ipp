"""
Audio Copilot

Official Driver Plugin
Waves

Console information tests.
"""

from src.official_drivers.waves.models.console_info import (
    ConsoleInfo,
)


def test_default_console_info() -> None:
    """
    Deve criar informações da console padrão.
    """

    console = ConsoleInfo()

    assert console.manufacturer == ""
    assert console.family == ""
    assert console.model == ""


def test_manufacturer_name() -> None:
    """
    Deve retornar o fabricante.
    """

    console = ConsoleInfo(
        manufacturer="Waves",
    )

    assert console.manufacturer_name() == "Waves"


def test_family_name() -> None:
    """
    Deve retornar a família.
    """

    console = ConsoleInfo(
        family="eMotion LV1",
    )

    assert console.family_name() == "eMotion LV1"


def test_model_name() -> None:
    """
    Deve retornar o modelo.
    """

    console = ConsoleInfo(
        model="LV1",
    )

    assert console.model_name() == "LV1"


def test_repr() -> None:
    """
    Deve gerar representação textual.
    """

    console = ConsoleInfo(
        manufacturer="Waves",
        family="eMotion LV1",
        model="LV1",
    )

    assert repr(console) == (
        "ConsoleInfo("
        "manufacturer='Waves', "
        "family='eMotion LV1', "
        "model='LV1')"
    )

