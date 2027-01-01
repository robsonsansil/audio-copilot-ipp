"""
Audio Copilot

Official Driver Plugin
Duonn

Tests for Atrium Series base.
"""

from src.official_drivers.duonn.common.atrium_base import (
    AtriumBase,
)
from src.official_drivers.duonn.constants import (
    MANUFACTURER,
)


def test_default_values():
    """
    Verifica os valores padrão.
    """

    base = AtriumBase()

    assert base.manufacturer == MANUFACTURER
    assert base.family == "Atrium Series"


def test_family_name():
    """
    Verifica o método family_name().
    """

    base = AtriumBase()

    assert base.family_name() == "Atrium Series"


def test_supports_remote_control():
    """
    Verifica o método supports_remote_control().
    """

    base = AtriumBase()

    assert base.supports_remote_control() is False


def test_supports_usb_recording():
    """
    Verifica o método supports_usb_recording().
    """

    base = AtriumBase()

    assert base.supports_usb_recording() is False


def test_repr():
    """
    Verifica a representação textual.
    """

    base = AtriumBase()

    expected = (
        "AtriumBase("
        f"manufacturer='{MANUFACTURER}', "
        "family='Atrium Series')"
    )

    assert repr(base) == expected

