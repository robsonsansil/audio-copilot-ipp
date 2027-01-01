"""
Audio Copilot

Official Driver Plugin
PreSonus

Series V console tests.
"""

from src.official_drivers.presonus.common.studiolive_base import (
    StudioLiveBase,
)
from src.official_drivers.presonus.studiolive.series_v import (
    SeriesV,
)


def test_inherits_studiolive_base() -> None:
    """
    Deve herdar de StudioLiveBase.
    """

    console = SeriesV()

    assert isinstance(console, StudioLiveBase)


def test_default_manufacturer() -> None:
    """
    Deve possuir o fabricante correto.
    """

    console = SeriesV()

    assert console.manufacturer == "PreSonus"


def test_default_family() -> None:
    """
    Deve possuir a família correta.
    """

    console = SeriesV()

    assert console.family == "StudioLive Series"


def test_default_model() -> None:
    """
    Deve possuir o modelo correto.
    """

    console = SeriesV()

    assert console.model == "Series V"


def test_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    console = SeriesV()

    assert console.model_name() == "Series V"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo é suportado.
    """

    console = SeriesV()

    assert console.supports_model() is True


def test_repr() -> None:
    """
    Deve gerar representação textual da classe.
    """

    console = SeriesV()

    assert repr(console) == (
        "SeriesV("
        "manufacturer='PreSonus', "
        "family='StudioLive Series', "
        "model='Series V')"
    )

