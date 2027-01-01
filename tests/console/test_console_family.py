"""
Testes do ConsoleFamily.
"""

from console.console_family import (
    ConsoleFamily,
)


def test_ui() -> None:
    """
    Deve possuir a família
    Ui.
    """

    assert (
        ConsoleFamily.UI.value
        == "Ui"
    )


def test_x32() -> None:
    """
    Deve possuir a família
    X32.
    """

    assert (
        ConsoleFamily.X32.value
        == "X32"
    )


def test_wing() -> None:
    """
    Deve possuir a família
    Wing.
    """

    assert (
        ConsoleFamily.WING.value
        == "Wing"
    )


def test_sq() -> None:
    """
    Deve possuir a família
    SQ.
    """

    assert (
        ConsoleFamily.SQ.value
        == "SQ"
    )


def test_cq() -> None:
    """
    Deve possuir a família
    CQ.
    """

    assert (
        ConsoleFamily.CQ.value
        == "CQ"
    )


def test_avantis() -> None:
    """
    Deve possuir a família
    Avantis.
    """

    assert (
        ConsoleFamily.AVANTIS.value
        == "Avantis"
    )


def test_qu() -> None:
    """
    Deve possuir a família
    Qu.
    """

    assert (
        ConsoleFamily.QU.value
        == "Qu"
    )


def test_tf() -> None:
    """
    Deve possuir a família
    TF.
    """

    assert (
        ConsoleFamily.TF.value
        == "TF"
    )


def test_dm() -> None:
    """
    Deve possuir a família
    DM.
    """

    assert (
        ConsoleFamily.DM.value
        == "DM"
    )


def test_cl() -> None:
    """
    Deve possuir a família
    CL.
    """

    assert (
        ConsoleFamily.CL.value
        == "CL"
    )


def test_ql() -> None:
    """
    Deve possuir a família
    QL.
    """

    assert (
        ConsoleFamily.QL.value
        == "QL"
    )


def test_studiolive() -> None:
    """
    Deve possuir a família
    StudioLive.
    """

    assert (
        ConsoleFamily.STUDIOLIVE.value
        == "StudioLive"
    )


def test_unknown() -> None:
    """
    Deve possuir a família
    desconhecida.
    """

    assert (
        ConsoleFamily.UNKNOWN.value
        == "Desconhecida"
    )


def test_str() -> None:
    """
    Deve retornar a descrição
    da família.
    """

    assert (
        str(
            ConsoleFamily.UI,
        )
        == "Ui"
    )


def test_enum_quantity() -> None:
    """
    Deve possuir todas as
    famílias suportadas.
    """

    assert (
        len(
            ConsoleFamily,
        )
        == 13
    )


