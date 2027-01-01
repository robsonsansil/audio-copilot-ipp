"""
Tests for MidasCapabilityRegistry.
"""

from src.official_drivers.midas.capabilities.capability import (
    MidasCapability,
)
from src.official_drivers.midas.capabilities.capability_registry import (
    MidasCapabilityRegistry,
)
from src.official_drivers.midas.models.capability_info import (
    CapabilityInfo,
)


def create_capability(
    name: str = "Mute",
) -> MidasCapability:
    """
    Cria uma capacidade para testes.
    """

    return MidasCapability(
        info=CapabilityInfo(
            name=name,
            category="Channel",
        ),
    )


def test_register() -> None:
    """
    Deve registrar uma capacidade.
    """

    registry = MidasCapabilityRegistry()

    capability = create_capability()

    registry.register(capability)

    assert registry.capability_count == 1
    assert registry.contains("Mute") is True


def test_unregister() -> None:
    """
    Deve remover uma capacidade registrada.
    """

    registry = MidasCapabilityRegistry()

    capability = create_capability()

    registry.register(capability)
    registry.unregister("Mute")

    assert registry.capability_count == 0
    assert registry.contains("Mute") is False


def test_get() -> None:
    """
    Deve retornar uma capacidade registrada.
    """

    registry = MidasCapabilityRegistry()

    capability = create_capability()

    registry.register(capability)

    result = registry.get("Mute")

    assert result is capability


def test_get_unknown() -> None:
    """
    Deve retornar None para uma capacidade inexistente.
    """

    registry = MidasCapabilityRegistry()

    assert registry.get("Unknown") is None


def test_contains() -> None:
    """
    Deve verificar se uma capacidade está registrada.
    """

    registry = MidasCapabilityRegistry()

    registry.register(create_capability())

    assert registry.contains("Mute") is True
    assert registry.contains("Gain") is False


def test_clear() -> None:
    """
    Deve remover todas as capacidades.
    """

    registry = MidasCapabilityRegistry()

    registry.register(create_capability("Mute"))
    registry.register(create_capability("Gain"))

    registry.clear()

    assert registry.capability_count == 0
    assert registry.capabilities == {}


def test_repr() -> None:
    """
    Deve gerar uma representação textual.
    """

    registry = MidasCapabilityRegistry()

    registry.register(create_capability())

    representation = repr(registry)

    assert "MidasCapabilityRegistry" in representation
    assert "capabilities=1" in representation
