"""
Audio Copilot

Official Driver Plugin
Duonn

Tests for Atrium 20 console.
"""

from src.official_drivers.duonn.atrium.atrium20 import (
    Atrium20,
)
from src.official_drivers.duonn.constants import (
    MANUFACTURER,
)


def test_default_values():
    """
    Verifica os valores padrão.
    """

    console = Atrium20()

    assert console.manufacturer == MANUFACTURER
    assert console.family == "Atrium Series"
    assert console.model == "Atrium 20"


def test_family_name():
    """
    Verifica o método family_name().
    """

    console = Atrium20()

    assert console.family_name() == "Atrium Series"


def test_model_name():
    """
    Verifica o método model_name().
    """

    console = Atrium20()

    assert console.model_name() == "Atrium 20"


def test_supports_model():
    """
    Verifica o método supports_model().
    """

    console = Atrium20()

    assert console.supports_model() is True


def test_supports_remote_control():
    """
    Verifica o método supports_remote_control().
    """

    console = Atrium20()

    assert console.supports_remote_control() is False


def test_supports_usb_recording():
    """
    Verifica o método supports_usb_recording().
    """

    console = Atrium20()

    assert console.supports_usb_recording() is False


def test_repr():
    """
    Verifica a representação textual.
    """

    console = Atrium20()

    expected = (
        "Atrium20("
        f"manufacturer='{MANUFACTURER}', "
        "family='Atrium Series', "
        "model='Atrium 20')"
    )

    assert repr(console) == expected

