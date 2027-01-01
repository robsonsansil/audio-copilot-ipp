"""
Audio Copilot

Official Driver Plugin
Avid

Tests for VENUE console.
"""

from src.official_drivers.avid.common.venue_base import (
    VenueBase,
)
from src.official_drivers.avid.venue.venue import (
    Venue,
)


def test_inherits_from_venue_base() -> None:
    """
    Deve herdar de VenueBase.
    """

    venue = Venue()

    assert isinstance(venue, VenueBase)


def test_default_manufacturer() -> None:
    """
    Deve utilizar o fabricante padrão.
    """

    venue = Venue()

    assert venue.manufacturer == "Avid"


def test_default_family() -> None:
    """
    Deve utilizar a família padrão.
    """

    venue = Venue()

    assert venue.family == "VENUE Series"


def test_default_model() -> None:
    """
    Deve utilizar o modelo padrão.
    """

    venue = Venue()

    assert venue.model == "VENUE"


def test_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    venue = Venue()

    assert venue.model_name() == "VENUE"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo é suportado.
    """

    venue = Venue()

    assert venue.supports_model() is True


def test_repr() -> None:
    """
    Deve gerar a representação textual correta.
    """

    venue = Venue()

    assert repr(venue) == (
        "Venue("
        "manufacturer='Avid', "
        "family='VENUE Series', "
        "model='VENUE')"
    )

