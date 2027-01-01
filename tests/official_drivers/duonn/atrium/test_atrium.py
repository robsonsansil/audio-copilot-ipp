"""
Audio Copilot

Official Driver Plugin
Duonn

Tests for Atrium console.
"""

from src.official_drivers.duonn.atrium.atrium import (
    Atrium,
)
from src.official_drivers.duonn.constants import (
    MANUFACTURER,
)


def test_default_values():
    """
    Verifica os valores padrão.
    """

    console = Atrium()

    assert console.manufacturer == MANUFACTURER
    assert console.family == "Atrium Series"
    assert console.model == "Atrium"


def test_family_name():
    """
    Verifica o método family_name().
    """

    console = Atrium()

    assert console.family_name() == "Atrium Series"


def test_model_name():
    """
    Verifica o método model_name().
    """

    console = Atrium()

    assert console.model_name() == "Atrium"


def test_supports_model():
    """
    Verifica o método supports_model().
    """

    console = Atrium()

    assert console.supports_model() is True


def test_supports_remote_control():
    """
    Verifica o método supports_remote_control().
    """

    console = Atrium()

    assert console.supports_remote_control() is False


def test_supports_usb_recording():
    """
    Verifica o método supports_usb_recording().
    """

    console = Atrium()

    assert console.supports_usb_recording() is False


def test_repr():
    """
    Verifica a representação textual.
    """

    console = Atrium()

    expected = (
        "Atrium("
        f"manufacturer='{MANUFACTURER}', "
        "family='Atrium Series', "
        "model='Atrium')"
    )

    assert repr(console) == expected

