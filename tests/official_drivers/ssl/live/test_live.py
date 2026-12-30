"""
Tests for Official Driver Plugin
Solid State Logic

Live console.
"""

from src.official_drivers.ssl.common.live_base import (
    LiveBase,
)
from src.official_drivers.ssl.constants import (
    MANUFACTURER,
)
from src.official_drivers.ssl.live.live import (
    Live,
)


def test_default_values():
    """
    Deve criar o modelo Live com os valores padrÃ£o.
    """

    console = Live()

    assert console.manufacturer == MANUFACTURER
    assert console.family == "Live Series"
    assert console.model == "Live"


def test_inheritance():
    """
    Deve herdar de LiveBase.
    """

    console = Live()

    assert isinstance(console, LiveBase)


def test_family_name():
    """
    Deve retornar o nome da famÃ­lia.
    """

    console = Live()

    assert console.family_name() == "Live Series"


def test_model_name():
    """
    Deve retornar o nome do modelo.
    """

    console = Live()

    assert console.model_name() == "Live"


def test_supports_model():
    """
    Deve indicar que o modelo Ã© suportado.
    """

    console = Live()

    assert console.supports_model() is True


def test_supports_remote_control():
    """
    Nesta implementaÃ§Ã£o inicial deve retornar False.
    """

    console = Live()

    assert console.supports_remote_control() is False


def test_supports_recording():
    """
    Nesta implementaÃ§Ã£o inicial deve retornar False.
    """

    console = Live()

    assert console.supports_recording() is False


def test_repr():
    """
    Deve gerar uma representaÃ§Ã£o textual vÃ¡lida.
    """

    console = Live()

    assert repr(console) == (
        "Live("
        "manufacturer='Solid State Logic', "
        "family='Live Series', "
        "model='Live')"
    )


def test_slots():
    """
    Deve utilizar slots.
    """

    console = Live()

    assert hasattr(console, "__slots__")


def test_instance():
    """
    Deve ser possÃ­vel instanciar a classe.
    """

    console = Live()

    assert isinstance(console, Live)
