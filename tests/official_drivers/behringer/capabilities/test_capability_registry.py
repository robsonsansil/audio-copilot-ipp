"""
Tests for Behringer capability registry.
"""

from src.official_drivers.behringer.capabilities.capability import (
    BehringerCapability,
)
from src.official_drivers.behringer.capabilities.capability_registry import (
    BehringerCapabilityRegistry,
)


def test_registry_starts_empty():
    """Valida o estado inicial do registro."""

    registry = BehringerCapabilityRegistry()

    assert registry.count == 0
    assert registry.all() == []


def test_register_capability():
    """Valida o registro de uma capacidade."""

    registry = BehringerCapabilityRegistry()

    capability = BehringerCapability(
        name="gain",
        description="Gain control",
    )

    registry.register(capability)

    assert registry.count == 1
    assert registry.get("gain") is capability


def test_register_overwrites_existing():
    """Valida que um registro existente é substituído."""

    registry = BehringerCapabilityRegistry()

    first = BehringerCapability(
        name="gain",
        description="Old",
    )

    second = BehringerCapability(
        name="gain",
        description="New",
    )

    registry.register(first)
    registry.register(second)

    assert registry.count == 1
    assert registry.get("gain") is second


def test_unregister_capability():
    """Valida a remoção de uma capacidade."""

    registry = BehringerCapabilityRegistry()

    capability = BehringerCapability(name="mute")

    registry.register(capability)
    registry.unregister("mute")

    assert registry.count == 0
    assert registry.get("mute") is None


def test_unregister_unknown_capability():
    """Remover uma capacidade inexistente não deve gerar erro."""

    registry = BehringerCapabilityRegistry()

    registry.unregister("unknown")

    assert registry.count == 0


def test_get_unknown_capability():
    """Valida consulta de capacidade inexistente."""

    registry = BehringerCapabilityRegistry()

    assert registry.get("unknown") is None


def test_all_capabilities():
    """Valida retorno de todas as capacidades."""

    registry = BehringerCapabilityRegistry()

    gain = BehringerCapability(name="gain")
    mute = BehringerCapability(name="mute")

    registry.register(gain)
    registry.register(mute)

    capabilities = registry.all()

    assert len(capabilities) == 2
    assert gain in capabilities
    assert mute in capabilities


def test_all_returns_copy():
    """A lista retornada não deve alterar o registro."""

    registry = BehringerCapabilityRegistry()

    capability = BehringerCapability(name="eq")

    registry.register(capability)

    capabilities = registry.all()
    capabilities.clear()

    assert registry.count == 1
    assert registry.get("eq") is capability


def test_clear_registry():
    """Valida limpeza do registro."""

    registry = BehringerCapabilityRegistry()

    registry.register(BehringerCapability(name="gain"))
    registry.register(BehringerCapability(name="mute"))

    registry.clear()

    assert registry.count == 0
    assert registry.all() == []


def test_count_property():
    """Valida a propriedade count."""

    registry = BehringerCapabilityRegistry()

    assert registry.count == 0

    registry.register(BehringerCapability(name="gain"))

    assert registry.count == 1

    registry.register(BehringerCapability(name="mute"))

    assert registry.count == 2
