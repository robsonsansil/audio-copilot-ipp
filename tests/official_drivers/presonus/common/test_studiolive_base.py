"""
Audio Copilot

Official Driver Plugin
PreSonus

StudioLive Series base tests.
"""

from src.official_drivers.presonus.common.studiolive_base import (
    StudioLiveBase,
)
from src.official_drivers.presonus.constants import (
    MANUFACTURER,
)


def test_default_manufacturer() -> None:
    """
    Deve possuir o fabricante correto.
    """

    base = StudioLiveBase()

    assert base.manufacturer == MANUFACTURER


def test_default_family() -> None:
    """
    Deve possuir a famÃ­lia correta.
    """

    base = StudioLiveBase()

    assert base.family == "StudioLive Series"


def test_family_name() -> None:
    """
    Deve retornar o nome da famÃ­lia.
    """

    base = StudioLiveBase()

    assert base.family_name() == "StudioLive Series"


def test_supports_remote_control() -> None:
    """
    Deve indicar que o controle remoto ainda não Ã© suportado.
    """

    base = StudioLiveBase()

    assert base.supports_remote_control() is False


def test_supports_recording() -> None:
    """
    Deve indicar que a Gravação ainda não Ã© suportada.
    """

    base = StudioLiveBase()

    assert base.supports_recording() is False


def test_repr() -> None:
    """
    Deve gerar representaÃ§Ã£o textual da classe.
    """

    base = StudioLiveBase()

    assert repr(base) == (
        "StudioLiveBase("
        "manufacturer='PreSonus', "
        "family='StudioLive Series')"
    )

