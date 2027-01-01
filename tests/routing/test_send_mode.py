"""
Testes do SendMode.
"""

from routing.send_mode import (
    SendMode,
)


def test_pre_fader() -> None:
    """
    Deve possuir o modo
    PRE_FADER.
    """

    assert (
        SendMode.PRE_FADER.value
        == "Pre-Fader"
    )


def test_post_fader() -> None:
    """
    Deve possuir o modo
    POST_FADER.
    """

    assert (
        SendMode.POST_FADER.value
        == "Post-Fader"
    )


def test_pre_eq() -> None:
    """
    Deve possuir o modo
    PRE_EQ.
    """

    assert (
        SendMode.PRE_EQ.value
        == "Pre-EQ"
    )


def test_post_eq() -> None:
    """
    Deve possuir o modo
    POST_EQ.
    """

    assert (
        SendMode.POST_EQ.value
        == "Post-EQ"
    )


def test_fixed() -> None:
    """
    Deve possuir o modo
    FIXED.
    """

    assert (
        SendMode.FIXED.value
        == "Fixo"
    )


def test_enum_quantity() -> None:
    """
    Deve possuir todos os
    modos de envio.
    """

    assert (
        len(
            SendMode,
        )
        == 8
    )


def test_enum_uniqueness() -> None:
    """
    Todos os valores do enum
    devem ser únicos.
    """

    values = {
        item.value
        for item
        in SendMode
    }

    assert (
        len(values)
        == len(
            SendMode,
        )
    )



