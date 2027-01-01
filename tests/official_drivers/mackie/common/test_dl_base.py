"""
Audio Copilot

Official Driver Plugin
Mackie

DL Series base tests.
"""

from src.official_drivers.mackie.common.dl_base import (
    DLBase,
)
from src.official_drivers.mackie.constants import (
    MANUFACTURER,
)


def test_default_values() -> None:
    """
    Deve inicializar os valores padrÃ£o corretamente.
    """

    base = DLBase()

    assert base.manufacturer == MANUFACTURER
    assert base.family == "DL Series"


def test_family_name() -> None:
    """
    Deve retornar o nome da famÃ­lia.
    """

    base = DLBase()

    assert base.family_name() == "DL Series"


def test_supports_remote_control() -> None:
    """
    Nesta implementaÃ§Ã£o inicial não deve suportar
    controle remoto.
    """

    base = DLBase()

    assert base.supports_remote_control() is False


def test_supports_recording() -> None:
    """
    Nesta implementaÃ§Ã£o inicial não deve suportar
    Gravação.
    """

    base = DLBase()

    assert base.supports_recording() is False


def test_repr() -> None:
    """
    Deve gerar a representaÃ§Ã£o textual corretamente.
    """

    base = DLBase()

    assert repr(base) == (
        "DLBase("
        "manufacturer='Mackie', "
        "family='DL Series')"
    )

