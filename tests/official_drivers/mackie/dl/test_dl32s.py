"""
Audio Copilot

Official Driver Plugin
Mackie

DL32S console tests.
"""

from src.official_drivers.mackie.common.dl_base import (
    DLBase,
)
from src.official_drivers.mackie.dl.dl32s import (
    DL32S,
)


def test_inheritance() -> None:
    """
    Deve herdar da classe base da família.
    """

    console = DL32S()

    assert isinstance(console, DLBase)


def test_default_values() -> None:
    """
    Deve inicializar os valores padrão corretamente.
    """

    console = DL32S()

    assert console.manufacturer == "Mackie"
    assert console.family == "DL Series"
    assert console.model == "DL32S"


def test_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    console = DL32S()

    assert console.model_name() == "DL32S"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo é suportado.
    """

    console = DL32S()

    assert console.supports_model() is True


def test_repr() -> None:
    """
    Deve gerar a representação textual corretamente.
    """

    console = DL32S()

    assert repr(console) == (
        "DL32S("
        "manufacturer='Mackie', "
        "family='DL Series', "
        "model='DL32S')"
    )

