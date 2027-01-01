"""
Tests for Roland capabilities model.
"""

from src.official_drivers.roland.models.capabilities import (
    Capabilities,
)


def test_default_supports_scenes() -> None:
    """
    Deve iniciar sem suporte a cenas.
    """

    capabilities = Capabilities()

    assert capabilities.supports_scenes is False


def test_default_supports_dca() -> None:
    """
    Deve iniciar sem suporte a DCA.
    """

    capabilities = Capabilities()

    assert capabilities.supports_dca is False


def test_default_supports_usb_recording() -> None:
    """
    Deve iniciar sem suporte Ã  Gravação USB.
    """

    capabilities = Capabilities()

    assert capabilities.supports_usb_recording is False


def test_default_supports_remote_control() -> None:
    """
    Deve iniciar sem suporte ao controle remoto.
    """

    capabilities = Capabilities()

    assert capabilities.supports_remote_control is False


def test_has_scenes() -> None:
    """
    Deve retornar o suporte a cenas.
    """

    capabilities = Capabilities(supports_scenes=True)

    assert capabilities.has_scenes() is True


def test_has_dca() -> None:
    """
    Deve retornar o suporte a DCA.
    """

    capabilities = Capabilities(supports_dca=True)

    assert capabilities.has_dca() is True


def test_has_usb_recording() -> None:
    """
    Deve retornar o suporte Ã  Gravação USB.
    """

    capabilities = Capabilities(supports_usb_recording=True)

    assert capabilities.has_usb_recording() is True


def test_has_remote_control() -> None:
    """
    Deve retornar o suporte ao controle remoto.
    """

    capabilities = Capabilities(supports_remote_control=True)

    assert capabilities.has_remote_control() is True


def test_repr() -> None:
    """
    Deve retornar a representaÃ§Ã£o textual correta.
    """

    capabilities = Capabilities()

    assert repr(capabilities) == (
        "Capabilities("
        "supports_scenes=False, "
        "supports_dca=False, "
        "supports_usb_recording=False, "
        "supports_remote_control=False)"
    )

