"""
Audio Copilot

Official Driver Plugin
Soundcraft

Capability Info Tests.
"""

from src.official_drivers.soundcraft.models.capability_info import (
    CapabilityInfo,
)


def test_create_capability_info() -> None:
    """
    Deve criar uma CapabilityInfo com os valores
    informados.
    """
    capability = CapabilityInfo(
        name="mute",
        description="Mute channels",
        category="audio",
        supported=True,
        aliases=("silence", "mute_channel"),
    )

    assert capability.name == "mute"
    assert capability.description == "Mute channels"
    assert capability.category == "audio"
    assert capability.supported is True
    assert capability.aliases == (
        "silence",
        "mute_channel",
    )


def test_enabled_property() -> None:
    """
    Deve refletir o estado da capacidade.
    """
    capability = CapabilityInfo(
        name="gain",
        supported=True,
    )

    assert capability.enabled is True

    capability.disable()

    assert capability.enabled is False


def test_has_aliases_property() -> None:
    """
    Deve indicar corretamente a existência de
    aliases.
    """
    capability = CapabilityInfo(name="eq")

    assert capability.has_aliases is False

    capability = CapabilityInfo(
        name="eq",
        aliases=("equalizer",),
    )

    assert capability.has_aliases is True


def test_enable() -> None:
    """
    Deve habilitar a capacidade.
    """
    capability = CapabilityInfo(
        name="aux",
        supported=False,
    )

    capability.enable()

    assert capability.supported is True


def test_disable() -> None:
    """
    Deve desabilitar a capacidade.
    """
    capability = CapabilityInfo(name="aux")

    capability.disable()

    assert capability.supported is False


def test_reset() -> None:
    """
    Deve restaurar o estado padrão.
    """
    capability = CapabilityInfo(
        name="pan",
        supported=False,
    )

    capability.reset()

    assert capability.supported is True


def test_repr() -> None:
    """
    Deve gerar uma representação textual.
    """
    capability = CapabilityInfo(
        name="mute",
        category="audio",
        supported=True,
    )

    representation = repr(capability)

    assert "CapabilityInfo" in representation
    assert "mute" in representation
    assert "audio" in representation
    assert "supported=True" in representation
