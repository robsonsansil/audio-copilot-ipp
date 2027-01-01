"""
Audio Copilot

Testes do
ChangeCategory.
"""

from change_detector.change_category import (
    ChangeCategory,
)


def test_channel() -> None:
    """
    Deve possuir a
    categoria
    CHANNEL.
    """

    assert (
        ChangeCategory.CHANNEL
        == "channel"
    )


def test_bus() -> None:
    """
    Deve possuir a
    categoria BUS.
    """

    assert (
        ChangeCategory.BUS
        == "bus"
    )


def test_output() -> None:
    """
    Deve possuir a
    categoria
    OUTPUT.
    """

    assert (
        ChangeCategory.OUTPUT
        == "output"
    )


def test_processing() -> None:
    """
    Deve possuir a
    categoria
    PROCESSING.
    """

    assert (
        ChangeCategory.PROCESSING
        == "processing"
    )


def test_routing() -> None:
    """
    Deve possuir a
    categoria
    ROUTING.
    """

    assert (
        ChangeCategory.ROUTING
        == "routing"
    )


def test_global() -> None:
    """
    Deve possuir a
    categoria
    GLOBAL.
    """

    assert (
        ChangeCategory.GLOBAL
        == "global"
    )


def test_total_categories() -> None:
    """
    Deve possuir
    seis categorias.
    """

    assert (
        len(
            ChangeCategory,
        )
        == 6
    )


def test_instance() -> None:
    """
    Deve ser uma
    enumeração
    válida.
    """

    assert isinstance(
        ChangeCategory.CHANNEL,
        ChangeCategory,
    )


