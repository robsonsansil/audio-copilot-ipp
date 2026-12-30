"""
Tests for Official Driver Plugin
Solid State Logic

L200 console.
"""

from src.official_drivers.ssl.common.live_base import (
    LiveBase,
)
from src.official_drivers.ssl.constants import (
    MANUFACTURER,
)
from src.official_drivers.ssl.live.l200 import (
    L200,
)


def test_default_values():
    """
    Deve criar o modelo L200 com os valores padrÃ£o.
    """

    console = L200()

    assert console.manufacturer == MANUFACTURER
    assert console.family == "Live Series"
    assert console.model == "L200"


def test_inheritance():
    """
    Deve herdar de LiveBase.
    """

    console = L200()

    assert isinstance(console, LiveBase)


def test_family_name():
    """
    Deve retornar o nome da famÃ­lia.
    """

    console = L200()

    assert console.family_name() == "Live Series"


def test_model_name():
    """
    Deve retornar o nome do modelo.
    """

    console = L200()

    assert console.model_name() == "L200"


def test_supports_model():
    """
    Deve indicar que o modelo Ã© suportado.
    """

    console = L200()

    assert console.supports_model() is True


def test_supports_remote_control():
    """
    Nesta implementaÃ§Ã£o inicial deve retornar False.
    """

    console = L200()

    assert console.supports_remote_control() is False


def test_supports_recording():
    """
    Nesta implementaÃ§Ã£o inicial deve retornar False.
    """

    console = L200()

    assert console.supports_recording() is False


def test_repr():
    """
    Deve gerar uma representaÃ§Ã£o textual vÃ¡lida.
    """

    console = L200()

    assert repr(console) == (
        "L200("
        "manufacturer='Solid State Logic', "
        "family='Live Series', "
        "model='L200')"
    )


def test_slots():
    """
    Deve utilizar slots.
    """

    console = L200()

    assert hasattr(console, "__slots__")


def test_instance():
    """
    Deve ser possÃ­vel instanciar a classe.
    """

    console = L200()

    assert isinstance(console, L200)
