"""
Audio Copilot

Official Driver Plugin
Mackie

DL console tests.
"""

from src.official_drivers.mackie.dl.dl import (
    DL,
)
from src.official_drivers.mackie.common.dl_base import (
    DLBase,
)


def test_inheritance() -> None:
    """
    Deve herdar da classe base da família.
    """

    console = DL()

    assert isinstance(console, DLBase)


def test_default_values() -> None:
    """
    Deve inicializar os valores padrão corretamente.
    """

    console = DL()

    assert console.manufacturer == "Mackie"
    assert console.family == "DL Series"
    assert console.model == "DL"


def test_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    console = DL()

    assert console.model_name() == "DL"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo é suportado.
    """

    console = DL()

    assert console.supports_model() is True


def test_repr() -> None:
    """
    Deve gerar a representação textual corretamente.
    """

    console = DL()

    assert repr(console) == (
        "DL("
        "manufacturer='Mackie', "
        "family='DL Series', "
        "model='DL')"
    )

