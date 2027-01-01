"""
Audio Copilot

Official Driver Plugin
Duonn

Tests for Axios 12 console.
"""

from src.official_drivers.duonn.axios.axios12 import (
    Axios12,
)
from src.official_drivers.duonn.constants import (
    MANUFACTURER,
)


def test_default_values():
    """
    Verifica os valores padrão.
    """

    console = Axios12()

    assert console.manufacturer == MANUFACTURER
    assert console.family == "Axios Series"
    assert console.model == "Axios 12"


def test_family_name():
    """
    Verifica o método family_name().
    """

    console = Axios12()

    assert console.family_name() == "Axios Series"


def test_model_name():
    """
    Verifica o método model_name().
    """

    console = Axios12()

    assert console.model_name() == "Axios 12"


def test_supports_model():
    """
    Verifica o método supports_model().
    """

    console = Axios12()

    assert console.supports_model() is True


def test_supports_remote_control():
    """
    Verifica o método supports_remote_control().
    """

    console = Axios12()

    assert console.supports_remote_control() is False


def test_supports_usb_recording():
    """
    Verifica o método supports_usb_recording().
    """

    console = Axios12()

    assert console.supports_usb_recording() is False


def test_repr():
    """
    Verifica a representação textual.
    """

    console = Axios12()

    expected = (
        "Axios12("
        f"manufacturer='{MANUFACTURER}', "
        "family='Axios Series', "
        "model='Axios 12')"
    )

    assert repr(console) == expected

