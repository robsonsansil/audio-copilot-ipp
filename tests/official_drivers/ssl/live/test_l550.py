"""
Tests for Official Driver Plugin
Solid State Logic

L550 console.
"""

from src.official_drivers.ssl.common.live_base import (
    LiveBase,
)
from src.official_drivers.ssl.constants import (
    MANUFACTURER,
)
from src.official_drivers.ssl.live.l550 import (
    L550,
)


def test_default_values():
    """
    Deve criar o modelo L550 com os valores padrão.
    """

    console = L550()

    assert console.manufacturer == MANUFACTURER
    assert console.family == "Live Series"
    assert console.model == "L550"


def test_inheritance():
    """
    Deve herdar de LiveBase.
    """

    console = L550()

    assert isinstance(console, LiveBase)


def test_family_name():
    """
    Deve retornar o nome da família.
    """

    console = L550()

    assert console.family_name() == "Live Series"


def test_model_name():
    """
    Deve retornar o nome do modelo.
    """

    console = L550()

    assert console.model_name() == "L550"


def test_supports_model():
    """
    Deve indicar que o modelo é suportado.
    """

    console = L550()

    assert console.supports_model() is True


def test_supports_remote_control():
    """
    Nesta implementação inicial deve retornar False.
    """

    console = L550()

    assert console.supports_remote_control() is False


def test_supports_recording():
    """
    Nesta implementação inicial deve retornar False.
    """

    console = L550()

    assert console.supports_recording() is False


def test_repr():
    """
    Deve gerar uma representação textual válida.
    """

    console = L550()

    assert repr(console) == (
        "L550("
        "manufacturer='Solid State Logic', "
        "family='Live Series', "
        "model='L550')"
    )


def test_slots():
    """
    Deve utilizar slots.
    """

    console = L550()

    assert hasattr(console, "__slots__")


def test_instance():
    """
    Deve ser possível instanciar a classe.
    """

    console = L550()

    assert isinstance(console, L550)

