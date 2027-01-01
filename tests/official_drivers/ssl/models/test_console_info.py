"""
Tests for Official Driver Plugin
Solid State Logic

Console information model.
"""

from src.official_drivers.ssl.models.console_info import (
    ConsoleInfo,
)


def test_default_values():
    """
    Deve criar a classe com os valores padrão.
    """

    info = ConsoleInfo()

    assert info.manufacturer == ""
    assert info.family == ""
    assert info.model == ""


def test_manufacturer_name():
    """
    Deve retornar o fabricante.
    """

    info = ConsoleInfo(manufacturer="Solid State Logic")

    assert info.manufacturer_name() == "Solid State Logic"


def test_family_name():
    """
    Deve retornar a família.
    """

    info = ConsoleInfo(family="Live Series")

    assert info.family_name() == "Live Series"


def test_model_name():
    """
    Deve retornar o modelo.
    """

    info = ConsoleInfo(model="L550")

    assert info.model_name() == "L550"


def test_repr():
    """
    Deve gerar uma representação textual válida.
    """

    info = ConsoleInfo(
        manufacturer="Solid State Logic",
        family="Live Series",
        model="L550",
    )

    assert repr(info) == (
        "ConsoleInfo("
        "manufacturer='Solid State Logic', "
        "family='Live Series', "
        "model='L550')"
    )


def test_slots():
    """
    Deve utilizar slots.
    """

    info = ConsoleInfo()

    assert hasattr(info, "__slots__")


def test_instance():
    """
    Deve ser possível instanciar a classe.
    """

    info = ConsoleInfo()

    assert isinstance(info, ConsoleInfo)

