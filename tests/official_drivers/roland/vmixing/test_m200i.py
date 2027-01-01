"""
Tests for Roland M-200i console.
"""

from src.official_drivers.roland.constants import (
    MANUFACTURER,
)
from src.official_drivers.roland.vmixing.m200i import (
    M200i,
)


def test_default_values() -> None:
    """
    Deve criar a console com os valores padrÃ£o.
    """

    console = M200i()

    assert console.manufacturer == MANUFACTURER
    assert console.family == "V-Mixing Series"
    assert console.model == "M-200i"


def test_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    console = M200i()

    assert console.model_name() == "M-200i"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo Ã© suportado.
    """

    console = M200i()

    assert console.supports_model() is True


def test_family_name() -> None:
    """
    Deve retornar o nome da famÃ­lia herdado da classe base.
    """

    console = M200i()

    assert console.family_name() == "V-Mixing Series"


def test_supports_remote_control() -> None:
    """
    Deve indicar que o controle remoto ainda não Ã© suportado.
    """

    console = M200i()

    assert console.supports_remote_control() is False


def test_supports_usb_recording() -> None:
    """
    Deve indicar que a Gravação USB ainda não Ã© suportada.
    """

    console = M200i()

    assert console.supports_usb_recording() is False


def test_repr() -> None:
    """
    Deve retornar a representaÃ§Ã£o textual da classe.
    """

    console = M200i()

    assert repr(console) == (
        "M200i("
        f"manufacturer='{MANUFACTURER}', "
        "family='V-Mixing Series', "
        "model='M-200i')"
    )

