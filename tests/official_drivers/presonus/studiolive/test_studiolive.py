"""
Audio Copilot

Official Driver Plugin
PreSonus

StudioLive console tests.
"""

from src.official_drivers.presonus.studiolive.studiolive import (
    StudioLive,
)
from src.official_drivers.presonus.common.studiolive_base import (
    StudioLiveBase,
)


def test_inherits_studiolive_base() -> None:
    """
    Deve herdar de StudioLiveBase.
    """

    console = StudioLive()

    assert isinstance(console, StudioLiveBase)


def test_default_manufacturer() -> None:
    """
    Deve possuir o fabricante correto.
    """

    console = StudioLive()

    assert console.manufacturer == "PreSonus"


def test_default_family() -> None:
    """
    Deve possuir a família correta.
    """

    console = StudioLive()

    assert console.family == "StudioLive Series"


def test_default_model() -> None:
    """
    Deve possuir o modelo correto.
    """

    console = StudioLive()

    assert console.model == "StudioLive"


def test_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    console = StudioLive()

    assert console.model_name() == "StudioLive"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo é suportado.
    """

    console = StudioLive()

    assert console.supports_model() is True


def test_repr() -> None:
    """
    Deve gerar representação textual da classe.
    """

    console = StudioLive()

    assert repr(console) == (
        "StudioLive("
        "manufacturer='PreSonus', "
        "family='StudioLive Series', "
        "model='StudioLive')"
    )

