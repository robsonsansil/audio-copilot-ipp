"""
Audio Copilot

Official Driver Plugin
DiGiCo

Tests for S21 console.
"""

from src.official_drivers.digico.common.s_base import (
    SBase,
)
from src.official_drivers.digico.s.s21 import (
    S21,
)


def test_default_values() -> None:
    """
    Deve criar o modelo com os valores padrÃ£o.
    """

    console = S21()

    assert console.manufacturer == "DiGiCo"
    assert console.family == "S Series"
    assert console.model == "S21"


def test_inheritance() -> None:
    """
    Deve herdar de SBase.
    """

    console = S21()

    assert isinstance(console, SBase)


def test_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    console = S21()

    assert console.model_name() == "S21"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo Ã© suportado.
    """

    console = S21()

    assert console.supports_model() is True


def test_family_name() -> None:
    """
    Deve retornar o nome da famÃ­lia.
    """

    console = S21()

    assert console.family_name() == "S Series"


def test_supports_remote_control() -> None:
    """
    Deve herdar o comportamento da classe base.
    """

    console = S21()

    assert console.supports_remote_control() is False


def test_supports_usb_recording() -> None:
    """
    Deve herdar o comportamento da classe base.
    """

    console = S21()

    assert console.supports_usb_recording() is False


def test_repr() -> None:
    """
    Deve gerar uma representaÃ§Ã£o textual vÃ¡lida.
    """

    console = S21()

    assert repr(console) == (
        "S21("
        "manufacturer='DiGiCo', "
        "family='S Series', "
        "model='S21')"
    )


def test_model_type() -> None:
    """
    model deve ser string.
    """

    console = S21()

    assert isinstance(console.model, str)


def test_model_name_return_type() -> None:
    """
    model_name() deve retornar string.
    """

    console = S21()

    assert isinstance(console.model_name(), str)


def test_supports_model_return_type() -> None:
    """
    supports_model() deve retornar bool.
    """

    console = S21()

    assert isinstance(console.supports_model(), bool)


def test_dataclass_fields_exist() -> None:
    """
    Deve possuir todos os atributos esperados.
    """

    console = S21()

    assert hasattr(console, "manufacturer")
    assert hasattr(console, "family")
    assert hasattr(console, "model")


def test_methods_are_consistent() -> None:
    """
    Os mÃ©todos devem refletir corretamente os atributos.
    """

    console = S21()

    assert console.family_name() == console.family
    assert console.model_name() == console.model
    assert console.supports_model() is True


def test_model_not_empty() -> None:
    """
    O nome do modelo não deve ser vazio.
    """

    console = S21()

    assert console.model_name() != ""


def test_family_and_model_values() -> None:
    """
    Deve utilizar os nomes oficiais da famÃ­lia e do modelo.
    """

    console = S21()

    assert console.family == "S Series"
    assert console.model == "S21"

