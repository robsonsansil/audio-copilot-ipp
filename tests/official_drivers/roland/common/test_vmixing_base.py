"""
Tests for Roland V-Mixing Series base.
"""

from src.official_drivers.roland.common.vmixing_base import (
    VMixingBase,
)
from src.official_drivers.roland.constants import (
    MANUFACTURER,
)


def test_default_values() -> None:
    """
    Deve criar a classe com os valores padrÃ£o.
    """

    base = VMixingBase()

    assert base.manufacturer == MANUFACTURER
    assert base.family == "V-Mixing Series"


def test_family_name() -> None:
    """
    Deve retornar o nome da famÃ­lia.
    """

    base = VMixingBase()

    assert base.family_name() == "V-Mixing Series"


def test_supports_remote_control() -> None:
    """
    Deve indicar que o controle remoto ainda não Ã© suportado.
    """

    base = VMixingBase()

    assert base.supports_remote_control() is False


def test_supports_usb_recording() -> None:
    """
    Deve indicar que a Gravação USB ainda não Ã© suportada.
    """

    base = VMixingBase()

    assert base.supports_usb_recording() is False


def test_repr() -> None:
    """
    Deve retornar a representaÃ§Ã£o textual da classe.
    """

    base = VMixingBase()

    assert repr(base) == (
        "VMixingBase("
        f"manufacturer='{MANUFACTURER}', "
        "family='V-Mixing Series')"
    )

