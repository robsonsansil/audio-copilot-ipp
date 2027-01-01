"""
Audio Copilot

Official Driver Plugin
Midas

Tests for MR Series base.
"""

from src.official_drivers.midas.common.mr_base import (
    MRBase,
)
from src.official_drivers.midas.constants import (
    MANUFACTURER,
)


def test_default_values() -> None:
    """
    Deve criar a classe com os valores padrÃ£o.
    """

    base = MRBase()

    assert base.manufacturer == MANUFACTURER
    assert base.family == "MR Series"


def test_family_name() -> None:
    """
    Deve retornar o nome da famÃ­lia.
    """

    base = MRBase()

    assert base.family_name() == "MR Series"


def test_supports_remote_control() -> None:
    """
    Deve retornar False para suporte remoto.
    """

    base = MRBase()

    assert base.supports_remote_control() is False


def test_supports_recording() -> None:
    """
    Deve retornar False para Gravação.
    """

    base = MRBase()

    assert base.supports_recording() is False


def test_repr() -> None:
    """
    Deve gerar representaÃ§Ã£o textual correta.
    """

    base = MRBase()

    assert repr(base) == (
        "MRBase("
        f"manufacturer='{MANUFACTURER}', "
        "family='MR Series')"
    )

