"""
Audio Copilot

Official Driver Plugin
Duonn

Tests for capabilities model.
"""

from src.official_drivers.duonn.models.capabilities import (
    Capabilities,
)


def test_default_values():
    """
    Verifica os valores padrão.
    """

    capabilities = Capabilities()

    assert capabilities.supports_scenes is False
    assert capabilities.supports_dca is False
    assert capabilities.supports_usb_recording is False
    assert capabilities.supports_remote_control is False


def test_has_scenes():
    """
    Verifica o método has_scenes().
    """

    capabilities = Capabilities(supports_scenes=True)

    assert capabilities.has_scenes() is True


def test_has_dca():
    """
    Verifica o método has_dca().
    """

    capabilities = Capabilities(supports_dca=True)

    assert capabilities.has_dca() is True


def test_has_usb_recording():
    """
    Verifica o método has_usb_recording().
    """

    capabilities = Capabilities(supports_usb_recording=True)

    assert capabilities.has_usb_recording() is True


def test_has_remote_control():
    """
    Verifica o método has_remote_control().
    """

    capabilities = Capabilities(supports_remote_control=True)

    assert capabilities.has_remote_control() is True


def test_repr():
    """
    Verifica a representação textual.
    """

    capabilities = Capabilities(
        supports_scenes=True,
        supports_dca=True,
        supports_usb_recording=False,
        supports_remote_control=True,
    )

    expected = (
        "Capabilities("
        "supports_scenes=True, "
        "supports_dca=True, "
        "supports_usb_recording=False, "
        "supports_remote_control=True)"
    )

    assert repr(capabilities) == expected

