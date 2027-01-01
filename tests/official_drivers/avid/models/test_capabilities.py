"""
Audio Copilot

Official Driver Plugin
Avid

Tests for capabilities model.
"""

from src.official_drivers.avid.models.capabilities import (
    Capabilities,
)


def test_default_supports_snapshots() -> None:
    """
    Deve iniciar sem suporte a snapshots.
    """

    capabilities = Capabilities()

    assert capabilities.supports_snapshots is False


def test_default_supports_vca() -> None:
    """
    Deve iniciar sem suporte a VCAs.
    """

    capabilities = Capabilities()

    assert capabilities.supports_vca is False


def test_default_supports_recording() -> None:
    """
    Deve iniciar sem suporte Ã  Gravação.
    """

    capabilities = Capabilities()

    assert capabilities.supports_recording is False


def test_default_supports_remote_control() -> None:
    """
    Deve iniciar sem suporte ao controle remoto.
    """

    capabilities = Capabilities()

    assert capabilities.supports_remote_control is False


def test_has_snapshots() -> None:
    """
    Deve retornar o estado do suporte a snapshots.
    """

    capabilities = Capabilities(supports_snapshots=True)

    assert capabilities.has_snapshots() is True


def test_has_vca() -> None:
    """
    Deve retornar o estado do suporte a VCAs.
    """

    capabilities = Capabilities(supports_vca=True)

    assert capabilities.has_vca() is True


def test_has_recording() -> None:
    """
    Deve retornar o estado do suporte Ã  Gravação.
    """

    capabilities = Capabilities(supports_recording=True)

    assert capabilities.has_recording() is True


def test_has_remote_control() -> None:
    """
    Deve retornar o estado do suporte ao controle remoto.
    """

    capabilities = Capabilities(supports_remote_control=True)

    assert capabilities.has_remote_control() is True


def test_repr() -> None:
    """
    Deve gerar a representaÃ§Ã£o textual correta.
    """

    capabilities = Capabilities()

    assert repr(capabilities) == (
        "Capabilities("
        "supports_snapshots=False, "
        "supports_vca=False, "
        "supports_recording=False, "
        "supports_remote_control=False)"
    )

