"""
Audio Copilot

Official Driver Plugin
Midas

Tests for MR18 console.
"""

from src.official_drivers.midas.constants import (
    MANUFACTURER,
)
from src.official_drivers.midas.mr.mr18 import (
    MR18,
)


def test_default_values() -> None:
    """
    Deve criar a classe com os valores padrão.
    """

    console = MR18()

    assert console.manufacturer == MANUFACTURER
    assert console.family == "MR Series"
    assert console.model == "MR18"


def test_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    console = MR18()

    assert console.model_name() == "MR18"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo é suportado.
    """

    console = MR18()

    assert console.supports_model() is True


def test_inherited_methods() -> None:
    """
    Deve herdar corretamente os métodos da classe base.
    """

    console = MR18()

    assert console.family_name() == "MR Series"
    assert console.supports_remote_control() is False
    assert console.supports_recording() is False


def test_repr() -> None:
    """
    Deve gerar representação textual correta.
    """

    console = MR18()

    assert repr(console) == (
        "MR18("
        f"manufacturer='{MANUFACTURER}', "
        "family='MR Series', "
        "model='MR18')"
    )

