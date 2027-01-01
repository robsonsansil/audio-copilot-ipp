"""
Testes do ConsoleModel.
"""

import pytest

from console.console_family import (
    ConsoleFamily,
)
from console.console_model import (
    ConsoleModel,
)
from console.manufacturer import (
    Manufacturer,
)


def create_model() -> ConsoleModel:
    """
    Cria um modelo de console
    para os testes.
    """

    return ConsoleModel(
        name="Ui24R",
        manufacturer=Manufacturer.SOUNDCRAFT,
        family=ConsoleFamily.UI,
    )


def test_name() -> None:
    """
    Deve armazenar o nome
    do modelo.
    """

    model = create_model()

    assert (
        model.name
        == "Ui24R"
    )


def test_manufacturer() -> None:
    """
    Deve armazenar o
    fabricante.
    """

    model = create_model()

    assert (
        model.manufacturer
        == Manufacturer.SOUNDCRAFT
    )


def test_family() -> None:
    """
    Deve armazenar a
    família.
    """

    model = create_model()

    assert (
        model.family
        == ConsoleFamily.UI
    )


def test_str() -> None:
    """
    Deve retornar o nome
    do modelo.
    """

    model = create_model()

    assert (
        str(
            model,
        )
        == "Ui24R"
    )


def test_equals() -> None:
    """
    Deve considerar iguais
    dois modelos com os
    mesmos valores.
    """

    first = create_model()

    second = create_model()

    assert (
        first == second
    )


def test_not_equals() -> None:
    """
    Deve considerar diferentes
    modelos distintos.
    """

    first = create_model()

    second = ConsoleModel(
        name="Ui16",
        manufacturer=Manufacturer.SOUNDCRAFT,
        family=ConsoleFamily.UI,
    )

    assert (
        first != second
    )


def test_is_frozen() -> None:
    """
    Não deve permitir alterar
    os atributos do modelo.
    """

    model = create_model()

    with pytest.raises(
        AttributeError,
    ):
        model.name = "Ui16"


