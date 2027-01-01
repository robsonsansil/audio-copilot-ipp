"""
Audio Copilot

Official Driver Plugin
Duonn

Tests for Axios Series base.
"""

from src.official_drivers.duonn.common.axios_base import (
    AxiosBase,
)
from src.official_drivers.duonn.constants import (
    MANUFACTURER,
)


def test_default_values():
    """
    Verifica os valores padrão.
    """

    base = AxiosBase()

    assert base.manufacturer == MANUFACTURER
    assert base.family == "Axios Series"


def test_family_name():
    """
    Verifica o método family_name().
    """

    base = AxiosBase()

    assert base.family_name() == "Axios Series"


def test_supports_remote_control():
    """
    Verifica o método supports_remote_control().
    """

    base = AxiosBase()

    assert base.supports_remote_control() is False


def test_supports_usb_recording():
    """
    Verifica o método supports_usb_recording().
    """

    base = AxiosBase()

    assert base.supports_usb_recording() is False


def test_repr():
    """
    Verifica a representação textual.
    """

    base = AxiosBase()

    expected = (
        "AxiosBase("
        f"manufacturer='{MANUFACTURER}', "
        "family='Axios Series')"
    )

    assert repr(base) == expected

