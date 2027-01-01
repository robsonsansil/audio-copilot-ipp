"""
Audio Copilot

Official Driver Plugin
Midas

Tests for MR12 console.
"""

from src.official_drivers.midas.constants import (
    MANUFACTURER,
)
from src.official_drivers.midas.mr.mr12 import (
    MR12,
)


def test_default_values() -> None:
    """
    Deve criar a classe com os valores padrão.
    """

    console = MR12()

    assert console.manufacturer == MANUFACTURER
    assert console.family == "MR Series"
    assert console.model == "MR12"


def test_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    console = MR12()

    assert console.model_name() == "MR12"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo é suportado.
    """

    console = MR12()

    assert console.supports_model() is True


def test_inherited_methods() -> None:
    """
    Deve herdar corretamente os métodos da classe base.
    """

    console = MR12()

    assert console.family_name() == "MR Series"
    assert console.supports_remote_control() is False
    assert console.supports_recording() is False


def test_repr() -> None:
    """
    Deve gerar representação textual correta.
    """

    console = MR12()

    assert repr(console) == (
        "MR12("
        f"manufacturer='{MANUFACTURER}', "
        "family='MR Series', "
        "model='MR12')"
    )

