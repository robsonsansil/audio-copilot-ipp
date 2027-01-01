"""
Tests

Official Driver Plugin
Yamaha

Tests for TF1 console.
"""

from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)
from src.official_drivers.yamaha.tf.tf1 import (
    TF1,
)


def test_tf1_default_values() -> None:
    """
    Deve criar a TF1 com os valores padrão.
    """

    console = TF1()

    assert console.manufacturer == MANUFACTURER
    assert console.family == "TF Series"
    assert console.model == "TF1"


def test_model_name() -> None:
    """
    Deve retornar corretamente o nome do modelo.
    """

    console = TF1()

    assert console.model_name() == "TF1"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo é suportado.
    """

    console = TF1()

    assert console.supports_model() is True


def test_inherited_family_information() -> None:
    """
    Deve herdar corretamente as informações da família TF.
    """

    console = TF1()

    assert console.family_name() == "TF Series"
    assert console.supports_dante() is False
    assert console.supports_remote_control() is False


def test_repr() -> None:
    """
    Deve gerar uma representação textual contendo
    fabricante, família e modelo.
    """

    console = TF1()

    representation = repr(console)

    assert "TF1" in representation
    assert "TF Series" in representation
    assert MANUFACTURER in representation

