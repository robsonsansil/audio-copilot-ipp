"""
Audio Copilot

Official Driver Plugin
Avid

Tests for S6L console.
"""

from src.official_drivers.avid.common.venue_base import (
    VenueBase,
)
from src.official_drivers.avid.venue.s6l import (
    S6L,
)


def test_inherits_from_venue_base() -> None:
    """
    Deve herdar de VenueBase.
    """

    console = S6L()

    assert isinstance(console, VenueBase)


def test_default_manufacturer() -> None:
    """
    Deve utilizar o fabricante padrão.
    """

    console = S6L()

    assert console.manufacturer == "Avid"


def test_default_family() -> None:
    """
    Deve utilizar a família padrão.
    """

    console = S6L()

    assert console.family == "VENUE Series"


def test_default_model() -> None:
    """
    Deve utilizar o modelo padrão.
    """

    console = S6L()

    assert console.model == "S6L"


def test_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    console = S6L()

    assert console.model_name() == "S6L"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo é suportado.
    """

    console = S6L()

    assert console.supports_model() is True


def test_repr() -> None:
    """
    Deve gerar a representação textual correta.
    """

    console = S6L()

    assert repr(console) == (
        "S6L("
        "manufacturer='Avid', "
        "family='VENUE Series', "
        "model='S6L')"
    )

