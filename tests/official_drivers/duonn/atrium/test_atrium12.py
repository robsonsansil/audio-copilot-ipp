"""
Audio Copilot

Official Driver Plugin
Duonn

Tests for Atrium 12 console.
"""

from src.official_drivers.duonn.atrium.atrium12 import (
    Atrium12,
)
from src.official_drivers.duonn.constants import (
    MANUFACTURER,
)


def test_default_values():
    """
    Verifica os valores padrão.
    """

    console = Atrium12()

    assert console.manufacturer == MANUFACTURER
    assert console.family == "Atrium Series"
    assert console.model == "Atrium 12"


def test_family_name():
    """
    Verifica o método family_name().
    """

    console = Atrium12()

    assert console.family_name() == "Atrium Series"


def test_model_name():
    """
    Verifica o método model_name().
    """

    console = Atrium12()

    assert console.model_name() == "Atrium 12"


def test_supports_model():
    """
    Verifica o método supports_model().
    """

    console = Atrium12()

    assert console.supports_model() is True


def test_supports_remote_control():
    """
    Verifica o método supports_remote_control().
    """

    console = Atrium12()

    assert console.supports_remote_control() is False


def test_supports_usb_recording():
    """
    Verifica o método supports_usb_recording().
    """

    console = Atrium12()

    assert console.supports_usb_recording() is False


def test_repr():
    """
    Verifica a representação textual.
    """

    console = Atrium12()

    expected = (
        "Atrium12("
        f"manufacturer='{MANUFACTURER}', "
        "family='Atrium Series', "
        "model='Atrium 12')"
    )

    assert repr(console) == expected

