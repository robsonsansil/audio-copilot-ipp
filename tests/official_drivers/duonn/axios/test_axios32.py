"""
Audio Copilot

Official Driver Plugin
Duonn

Tests for Axios 32 console.
"""

from src.official_drivers.duonn.axios.axios32 import (
    Axios32,
)
from src.official_drivers.duonn.constants import (
    MANUFACTURER,
)


def test_default_values():
    """
    Verifica os valores padrão.
    """

    console = Axios32()

    assert console.manufacturer == MANUFACTURER
    assert console.family == "Axios Series"
    assert console.model == "Axios 32"


def test_family_name():
    """
    Verifica o método family_name().
    """

    console = Axios32()

    assert console.family_name() == "Axios Series"


def test_model_name():
    """
    Verifica o método model_name().
    """

    console = Axios32()

    assert console.model_name() == "Axios 32"


def test_supports_model():
    """
    Verifica o método supports_model().
    """

    console = Axios32()

    assert console.supports_model() is True


def test_supports_remote_control():
    """
    Verifica o método supports_remote_control().
    """

    console = Axios32()

    assert console.supports_remote_control() is False


def test_supports_usb_recording():
    """
    Verifica o método supports_usb_recording().
    """

    console = Axios32()

    assert console.supports_usb_recording() is False


def test_repr():
    """
    Verifica a representação textual.
    """

    console = Axios32()

    expected = (
        "Axios32("
        f"manufacturer='{MANUFACTURER}', "
        "family='Axios Series', "
        "model='Axios 32')"
    )

    assert repr(console) == expected

