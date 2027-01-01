"""
Audio Copilot

Official Driver Plugin
Waves

Capabilities tests.
"""

from src.official_drivers.waves.models.capabilities import (
    Capabilities,
)


def test_default_capabilities() -> None:
    """
    Deve criar capacidades padrÃ£o.
    """

    capabilities = Capabilities()

    assert capabilities.supports_snapshots is False
    assert capabilities.supports_groups is False
    assert capabilities.supports_recording is False
    assert capabilities.supports_remote_control is False


def test_has_snapshots() -> None:
    """
    Deve retornar suporte a snapshots.
    """

    capabilities = Capabilities(
        supports_snapshots=True,
    )

    assert capabilities.has_snapshots() is True


def test_has_groups() -> None:
    """
    Deve retornar suporte a grupos.
    """

    capabilities = Capabilities(
        supports_groups=True,
    )

    assert capabilities.has_groups() is True


def test_has_recording() -> None:
    """
    Deve retornar suporte Ã  Gravação.
    """

    capabilities = Capabilities(
        supports_recording=True,
    )

    assert capabilities.has_recording() is True


def test_has_remote_control() -> None:
    """
    Deve retornar suporte ao controle remoto.
    """

    capabilities = Capabilities(
        supports_remote_control=True,
    )

    assert capabilities.has_remote_control() is True


def test_repr() -> None:
    """
    Deve gerar representaÃ§Ã£o textual.
    """

    capabilities = Capabilities()

    assert repr(capabilities) == (
        "Capabilities("
        "supports_snapshots=False, "
        "supports_groups=False, "
        "supports_recording=False, "
        "supports_remote_control=False)"
    )

