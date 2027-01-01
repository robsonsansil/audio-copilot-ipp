"""
Audio Copilot

Official Driver Plugin
Midas

Tests for capability.
"""

from src.official_drivers.midas.capabilities.capability import (
    MidasCapability,
)
from src.official_drivers.midas.models.capability_info import (
    CapabilityInfo,
)


def create_capability(
    **kwargs,
) -> MidasCapability:
    """
    Cria uma capacidade para testes.
    """

    data = {
        "name": "Mute",
        "description": "Mute channel",
        "category": "Channel",
        "supported": True,
        "enabled": True,
        "experimental": False,
        "requires_connection": True,
    }

    data.update(kwargs)

    return MidasCapability(
        info=CapabilityInfo(**data),
    )


def test_is_available() -> None:
    """
    Deve indicar que a capacidade está disponível.
    """

    capability = create_capability()

    assert capability.is_available() is True


def test_is_not_available() -> None:
    """
    Deve indicar que a capacidade não está disponível.
    """

    capability = create_capability(
        enabled=False,
    )

    assert capability.is_available() is False


def test_is_experimental() -> None:
    """
    Deve indicar quando a capacidade é experimental.
    """

    capability = create_capability(
        experimental=True,
    )

    assert capability.is_experimental() is True


def test_requires_active_connection() -> None:
    """
    Deve indicar quando a capacidade exige conexão.
    """

    capability = create_capability()

    assert capability.requires_active_connection() is True


def test_name_property() -> None:
    """
    Deve retornar o nome da capacidade.
    """

    capability = create_capability()

    assert capability.name == "Mute"


def test_category_property() -> None:
    """
    Deve retornar a categoria da capacidade.
    """

    capability = create_capability()

    assert capability.category == "Channel"


def test_repr() -> None:
    """
    Deve gerar uma representação textual.
    """

    capability = create_capability()

    representation = repr(capability)

    assert "MidasCapability" in representation
    assert "Mute" in representation
    assert "available=True" in representation
