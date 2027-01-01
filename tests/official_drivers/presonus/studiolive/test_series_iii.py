"""
Audio Copilot

Official Driver Plugin
PreSonus

Series III console tests.
"""

from src.official_drivers.presonus.common.studiolive_base import (
    StudioLiveBase,
)
from src.official_drivers.presonus.studiolive.series_iii import (
    SeriesIII,
)


def test_inherits_studiolive_base() -> None:
    """
    Deve herdar de StudioLiveBase.
    """

    console = SeriesIII()

    assert isinstance(console, StudioLiveBase)


def test_default_manufacturer() -> None:
    """
    Deve possuir o fabricante correto.
    """

    console = SeriesIII()

    assert console.manufacturer == "PreSonus"


def test_default_family() -> None:
    """
    Deve possuir a família correta.
    """

    console = SeriesIII()

    assert console.family == "StudioLive Series"


def test_default_model() -> None:
    """
    Deve possuir o modelo correto.
    """

    console = SeriesIII()

    assert console.model == "Series III"


def test_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    console = SeriesIII()

    assert console.model_name() == "Series III"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo é suportado.
    """

    console = SeriesIII()

    assert console.supports_model() is True


def test_repr() -> None:
    """
    Deve gerar representação textual da classe.
    """

    console = SeriesIII()

    assert repr(console) == (
        "SeriesIII("
        "manufacturer='PreSonus', "
        "family='StudioLive Series', "
        "model='Series III')"
    )

