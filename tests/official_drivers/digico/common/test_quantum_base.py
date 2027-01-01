"""
Audio Copilot

Official Driver Plugin
DiGiCo

Tests for Quantum Series base.
"""

from src.official_drivers.digico.constants import (
    MANUFACTURER,
)
from src.official_drivers.digico.common.quantum_base import (
    QuantumBase,
)


def test_default_values() -> None:
    """
    Deve criar a classe com os valores padrÃ£o.
    """

    base = QuantumBase()

    assert base.manufacturer == MANUFACTURER
    assert base.family == "Quantum Series"


def test_family_name() -> None:
    """
    Deve retornar o nome da famÃ­lia.
    """

    base = QuantumBase()

    assert base.family_name() == "Quantum Series"


def test_supports_remote_control() -> None:
    """
    Deve indicar que o controle remoto ainda não Ã© suportado.
    """

    base = QuantumBase()

    assert base.supports_remote_control() is False


def test_supports_usb_recording() -> None:
    """
    Deve indicar que a Gravação USB ainda não Ã© suportada.
    """

    base = QuantumBase()

    assert base.supports_usb_recording() is False


def test_repr() -> None:
    """
    Deve gerar uma representaÃ§Ã£o textual vÃ¡lida.
    """

    base = QuantumBase()

    assert repr(base) == (
        "QuantumBase("
        "manufacturer='DiGiCo', "
        "family='Quantum Series')"
    )


def test_manufacturer_type() -> None:
    """
    manufacturer deve ser string.
    """

    base = QuantumBase()

    assert isinstance(base.manufacturer, str)


def test_family_type() -> None:
    """
    family deve ser string.
    """

    base = QuantumBase()

    assert isinstance(base.family, str)


def test_family_name_return_type() -> None:
    """
    family_name() deve retornar string.
    """

    base = QuantumBase()

    assert isinstance(base.family_name(), str)


def test_remote_control_return_type() -> None:
    """
    supports_remote_control() deve retornar bool.
    """

    base = QuantumBase()

    assert isinstance(base.supports_remote_control(), bool)


def test_usb_recording_return_type() -> None:
    """
    supports_usb_recording() deve retornar bool.
    """

    base = QuantumBase()

    assert isinstance(base.supports_usb_recording(), bool)


def test_dataclass_fields_exist() -> None:
    """
    Deve possuir todos os atributos esperados.
    """

    base = QuantumBase()

    assert hasattr(base, "manufacturer")
    assert hasattr(base, "family")


def test_manufacturer_value() -> None:
    """
    Deve utilizar o fabricante oficial.
    """

    base = QuantumBase()

    assert base.manufacturer == "DiGiCo"


def test_family_value() -> None:
    """
    Deve utilizar a famÃ­lia correta.
    """

    base = QuantumBase()

    assert base.family == "Quantum Series"


def test_methods_are_consistent() -> None:
    """
    Os mÃ©todos devem refletir corretamente os atributos.
    """

    base = QuantumBase()

    assert base.family_name() == base.family
    assert base.supports_remote_control() is False
    assert base.supports_usb_recording() is False


def test_family_not_empty() -> None:
    """
    O nome da famÃ­lia não deve ser vazio.
    """

    base = QuantumBase()

    assert base.family_name() != ""

