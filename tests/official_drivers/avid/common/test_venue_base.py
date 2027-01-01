"""
Audio Copilot

Official Driver Plugin
Avid

Tests for VENUE Series base.
"""

from src.official_drivers.avid.common.venue_base import (
    VenueBase,
)


def test_default_manufacturer() -> None:
    """
    Deve utilizar o fabricante padrÃ£o.
    """

    base = VenueBase()

    assert base.manufacturer == "Avid"


def test_default_family() -> None:
    """
    Deve utilizar a famÃ­lia padrÃ£o.
    """

    base = VenueBase()

    assert base.family == "VENUE Series"


def test_family_name() -> None:
    """
    Deve retornar o nome da famÃ­lia.
    """

    base = VenueBase()

    assert base.family_name() == "VENUE Series"


def test_supports_remote_control() -> None:
    """
    Nesta implementaÃ§Ã£o inicial não hÃ¡ suporte
    ao controle remoto.
    """

    base = VenueBase()

    assert base.supports_remote_control() is False


def test_supports_recording() -> None:
    """
    Nesta implementaÃ§Ã£o inicial não hÃ¡ suporte
    Ã  Gravação.
    """

    base = VenueBase()

    assert base.supports_recording() is False


def test_repr() -> None:
    """
    Deve gerar a representaÃ§Ã£o textual correta.
    """

    base = VenueBase()

    assert repr(base) == (
        "VenueBase("
        "manufacturer='Avid', "
        "family='VENUE Series')"
    )

