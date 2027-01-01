"""
Testes do Manufacturer.
"""

from console.manufacturer import (
    Manufacturer,
)


def test_soundcraft() -> None:
    """
    Deve possuir o fabricante
    Soundcraft.
    """

    assert (
        Manufacturer.SOUNDCRAFT.value
        == "Soundcraft"
    )


def test_behringer() -> None:
    """
    Deve possuir o fabricante
    Behringer.
    """

    assert (
        Manufacturer.BEHRINGER.value
        == "Behringer"
    )


def test_allen_heath() -> None:
    """
    Deve possuir o fabricante
    Allen & Heath.
    """

    assert (
        Manufacturer.ALLEN_HEATH.value
        == "Allen & Heath"
    )


def test_yamaha() -> None:
    """
    Deve possuir o fabricante
    Yamaha.
    """

    assert (
        Manufacturer.YAMAHA.value
        == "Yamaha"
    )


def test_presonus() -> None:
    """
    Deve possuir o fabricante
    PreSonus.
    """

    assert (
        Manufacturer.PRESONUS.value
        == "PreSonus"
    )


def test_midas() -> None:
    """
    Deve possuir o fabricante
    Midas.
    """

    assert (
        Manufacturer.MIDAS.value
        == "Midas"
    )


def test_unknown() -> None:
    """
    Deve possuir o fabricante
    desconhecido.
    """

    assert (
        Manufacturer.UNKNOWN.value
        == "Desconhecido"
    )


def test_str() -> None:
    """
    Deve retornar a descrição
    do fabricante.
    """

    assert (
        str(
            Manufacturer.SOUNDCRAFT,
        )
        == "Soundcraft"
    )


def test_enum_quantity() -> None:
    """
    Deve possuir todos os
    fabricantes suportados.
    """

    assert (
        len(
            Manufacturer,
        )
        == 9
    )


