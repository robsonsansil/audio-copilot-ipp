"""
Audio Copilot

Official Driver Plugin
DiGiCo

Tests for console information model.
"""

from src.official_drivers.digico.models.console_info import (
    ConsoleInfo,
)


def test_default_values() -> None:
    """
    Deve criar o objeto com os valores padrão.
    """

    info = ConsoleInfo()

    assert info.manufacturer == ""
    assert info.family == ""
    assert info.model == ""


def test_manufacturer_name() -> None:
    """
    Deve retornar o fabricante.
    """

    info = ConsoleInfo(manufacturer="DiGiCo")

    assert info.manufacturer_name() == "DiGiCo"


def test_family_name() -> None:
    """
    Deve retornar a família.
    """

    info = ConsoleInfo(family="Quantum Series")

    assert info.family_name() == "Quantum Series"


def test_model_name() -> None:
    """
    Deve retornar o modelo.
    """

    info = ConsoleInfo(model="Quantum338")

    assert info.model_name() == "Quantum338"


def test_repr() -> None:
    """
    Deve gerar uma representação textual válida.
    """

    info = ConsoleInfo(
        manufacturer="DiGiCo",
        family="Quantum Series",
        model="Quantum338",
    )

    assert repr(info) == (
        "ConsoleInfo("
        "manufacturer='DiGiCo', "
        "family='Quantum Series', "
        "model='Quantum338')"
    )


def test_manufacturer_type() -> None:
    """
    manufacturer deve ser string.
    """

    info = ConsoleInfo()

    assert isinstance(info.manufacturer, str)


def test_family_type() -> None:
    """
    family deve ser string.
    """

    info = ConsoleInfo()

    assert isinstance(info.family, str)


def test_model_type() -> None:
    """
    model deve ser string.
    """

    info = ConsoleInfo()

    assert isinstance(info.model, str)


def test_methods_return_expected_values() -> None:
    """
    Os métodos devem retornar os mesmos valores dos atributos.
    """

    info = ConsoleInfo(
        manufacturer="DiGiCo",
        family="SD Series",
        model="SD12",
    )

    assert info.manufacturer_name() == info.manufacturer
    assert info.family_name() == info.family
    assert info.model_name() == info.model


def test_dataclass_fields_exist() -> None:
    """
    Deve possuir todos os atributos esperados.
    """

    info = ConsoleInfo()

    assert hasattr(info, "manufacturer")
    assert hasattr(info, "family")
    assert hasattr(info, "model")


def test_empty_console_info() -> None:
    """
    Deve aceitar valores vazios.
    """

    info = ConsoleInfo()

    assert info.manufacturer_name() == ""
    assert info.family_name() == ""
    assert info.model_name() == ""


def test_custom_console_info() -> None:
    """
    Deve armazenar corretamente valores personalizados.
    """

    info = ConsoleInfo(
        manufacturer="DiGiCo",
        family="S Series",
        model="S31",
    )

    assert info.manufacturer_name() == "DiGiCo"
    assert info.family_name() == "S Series"
    assert info.model_name() == "S31"


def test_manufacturer_name_return_type() -> None:
    """
    manufacturer_name() deve retornar string.
    """

    info = ConsoleInfo()

    assert isinstance(info.manufacturer_name(), str)


def test_family_name_return_type() -> None:
    """
    family_name() deve retornar string.
    """

    info = ConsoleInfo()

    assert isinstance(info.family_name(), str)


def test_model_name_return_type() -> None:
    """
    model_name() deve retornar string.
    """

    info = ConsoleInfo()

    assert isinstance(info.model_name(), str)

