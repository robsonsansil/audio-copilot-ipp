"""
Audio Copilot

Official Driver Plugin
Avid

Tests for SC48 console.
"""

from src.official_drivers.avid.common.venue_base import (
    VenueBase,
)
from src.official_drivers.avid.venue.sc48 import (
    SC48,
)


def test_inherits_from_venue_base() -> None:
    """
    Deve herdar de VenueBase.
    """

    console = SC48()

    assert isinstance(console, VenueBase)


def test_default_manufacturer() -> None:
    """
    Deve utilizar o fabricante padrÃ£o.
    """

    console = SC48()

    assert console.manufacturer == "Avid"


def test_default_family() -> None:
    """
    Deve utilizar a famÃ­lia padrÃ£o.
    """

    console = SC48()

    assert console.family == "VENUE Series"


def test_default_model() -> None:
    """
    Deve utilizar o modelo padrÃ£o.
    """

    console = SC48()

    assert console.model == "SC48"


def test_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    console = SC48()

    assert console.model_name() == "SC48"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo Ã© suportado.
    """

    console = SC48()

    assert console.supports_model() is True


def test_repr() -> None:
    """
    Deve gerar a representaÃ§Ã£o textual correta.
    """

    console = SC48()

    assert repr(console) == (
        "SC48("
        "manufacturer='Avid', "
        "family='VENUE Series', "
        "model='SC48')"
    )
