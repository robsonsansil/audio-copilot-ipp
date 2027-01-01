"""
Tests

Official Driver Plugin
Yamaha

Tests for TF3 console.
"""

from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)
from src.official_drivers.yamaha.tf.tf3 import (
    TF3,
)


def test_tf3_default_values() -> None:
    """
    Deve criar a TF3 com os valores padrão.
    """

    console = TF3()

    assert console.manufacturer == MANUFACTURER
    assert console.family == "TF Series"
    assert console.model == "TF3"


def test_model_name() -> None:
    """
    Deve retornar corretamente o nome do modelo.
    """

    console = TF3()

    assert console.model_name() == "TF3"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo é suportado.
    """

    console = TF3()

    assert console.supports_model() is True


def test_inherited_family_information() -> None:
    """
    Deve herdar corretamente as informações da família TF.
    """

    console = TF3()

    assert console.family_name() == "TF Series"
    assert console.supports_dante() is False
    assert console.supports_remote_control() is False


def test_repr() -> None:
    """
    Deve gerar uma representação textual contendo
    fabricante, família e modelo.
    """

    console = TF3()

    representation = repr(console)

    assert "TF3" in representation
    assert "TF Series" in representation
    assert MANUFACTURER in representation

