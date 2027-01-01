"""
Audio Copilot

Official Driver Plugin
DiGiCo

Tests for S Series base.
"""

from src.official_drivers.digico.constants import (
    MANUFACTURER,
)
from src.official_drivers.digico.common.s_base import (
    SBase,
)


def test_default_values() -> None:
    """
    Deve criar a classe com os valores padrÃ£o.
    """

    base = SBase()

    assert base.manufacturer == MANUFACTURER
    assert base.family == "S Series"


def test_family_name() -> None:
    """
    Deve retornar o nome da famÃ­lia.
    """

    base = SBase()

    assert base.family_name() == "S Series"


def test_supports_remote_control() -> None:
    """
    Deve indicar que o controle remoto ainda não Ã© suportado.
    """

    base = SBase()

    assert base.supports_remote_control() is False


def test_supports_usb_recording() -> None:
    """
    Deve indicar que a Gravação USB ainda não Ã© suportada.
    """

    base = SBase()

    assert base.supports_usb_recording() is False


def test_repr() -> None:
    """
    Deve gerar uma representaÃ§Ã£o textual vÃ¡lida.
    """

    base = SBase()

    assert repr(base) == (
        "SBase("
        "manufacturer='DiGiCo', "
        "family='S Series')"
    )


def test_manufacturer_type() -> None:
    """
    manufacturer deve ser string.
    """

    base = SBase()

    assert isinstance(base.manufacturer, str)


def test_family_type() -> None:
    """
    family deve ser string.
    """

    base = SBase()

    assert isinstance(base.family, str)


def test_family_name_return_type() -> None:
    """
    family_name() deve retornar string.
    """

    base = SBase()

    assert isinstance(base.family_name(), str)


def test_remote_control_return_type() -> None:
    """
    supports_remote_control() deve retornar bool.
    """

    base = SBase()

    assert isinstance(base.supports_remote_control(), bool)


def test_usb_recording_return_type() -> None:
    """
    supports_usb_recording() deve retornar bool.
    """

    base = SBase()

    assert isinstance(base.supports_usb_recording(), bool)


def test_dataclass_fields_exist() -> None:
    """
    Deve possuir todos os atributos esperados.
    """

    base = SBase()

    assert hasattr(base, "manufacturer")
    assert hasattr(base, "family")


def test_manufacturer_value() -> None:
    """
    Deve utilizar o fabricante oficial.
    """

    base = SBase()

    assert base.manufacturer == "DiGiCo"


def test_family_value() -> None:
    """
    Deve utilizar a famÃ­lia correta.
    """

    base = SBase()

    assert base.family == "S Series"


def test_methods_are_consistent() -> None:
    """
    Os mÃ©todos devem refletir corretamente os atributos.
    """

    base = SBase()

    assert base.family_name() == base.family
    assert base.supports_remote_control() is False
    assert base.supports_usb_recording() is False


def test_family_not_empty() -> None:
    """
    O nome da famÃ­lia não deve ser vazio.
    """

    base = SBase()

    assert base.family_name() != ""

