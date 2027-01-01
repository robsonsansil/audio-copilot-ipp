"""
Audio Copilot

Official Driver Plugin
Mackie

Capabilities model tests.
"""

from src.official_drivers.mackie.models.capabilities import (
    Capabilities,
)


def test_default_values() -> None:
    """
    Deve inicializar com todos os recursos desabilitados.
    """

    capabilities = Capabilities()

    assert capabilities.supports_snapshots is False
    assert capabilities.supports_dca is False
    assert capabilities.supports_recording is False
    assert capabilities.supports_remote_control is False


def test_has_snapshots() -> None:
    """
    Deve retornar o suporte a snapshots.
    """

    capabilities = Capabilities(supports_snapshots=True)

    assert capabilities.has_snapshots() is True


def test_has_dca() -> None:
    """
    Deve retornar o suporte a DCAs.
    """

    capabilities = Capabilities(supports_dca=True)

    assert capabilities.has_dca() is True


def test_has_recording() -> None:
    """
    Deve retornar o suporte Ã  Gravação.
    """

    capabilities = Capabilities(supports_recording=True)

    assert capabilities.has_recording() is True


def test_has_remote_control() -> None:
    """
    Deve retornar o suporte ao controle remoto.
    """

    capabilities = Capabilities(supports_remote_control=True)

    assert capabilities.has_remote_control() is True


def test_repr() -> None:
    """
    Deve gerar a representaÃ§Ã£o textual corretamente.
    """

    capabilities = Capabilities()

    assert repr(capabilities) == (
        "Capabilities("
        "supports_snapshots=False, "
        "supports_dca=False, "
        "supports_recording=False, "
        "supports_remote_control=False)"
    )

