"""
Tests for Capability Registry.
"""

from src.official_drivers.soundcraft.capabilities.capability import Capability
from src.official_drivers.soundcraft.capabilities.capability_registry import (
    CapabilityRegistry,
)


def test_create_registry():
    registry = CapabilityRegistry()

    assert registry.count() == 0
    assert len(registry) == 0
    assert registry.all() == ()
    assert registry.names() == ()


def test_register_capability():
    registry = CapabilityRegistry()
    capability = Capability(name="gain")

    registry.register(capability)

    assert registry.count() == 1
    assert registry.exists("gain") is True
    assert registry.get("gain") is capability


def test_register_replaces_existing():
    registry = CapabilityRegistry()

    first = Capability(name="gain")
    second = Capability(
        name="gain",
        description="Updated",
    )

    registry.register(first)
    registry.register(second)

    assert registry.count() == 1
    assert registry.get("gain") is second


def test_unregister_existing():
    registry = CapabilityRegistry()
    capability = Capability(name="gain")

    registry.register(capability)
    registry.unregister("gain")

    assert registry.count() == 0
    assert registry.get("gain") is None
    assert registry.exists("gain") is False


def test_unregister_unknown_does_not_raise():
    registry = CapabilityRegistry()

    registry.unregister("unknown")

    assert registry.count() == 0


def test_get_unknown_returns_none():
    registry = CapabilityRegistry()

    assert registry.get("gain") is None


def test_exists():
    registry = CapabilityRegistry()

    registry.register(Capability(name="gain"))

    assert registry.exists("gain") is True
    assert registry.exists("mute") is False


def test_clear():
    registry = CapabilityRegistry()

    registry.register(Capability(name="gain"))
    registry.register(Capability(name="mute"))

    registry.clear()

    assert registry.count() == 0
    assert registry.all() == ()
    assert registry.names() == ()


def test_all_returns_tuple():
    registry = CapabilityRegistry()

    gain = Capability(name="gain")
    mute = Capability(name="mute")

    registry.register(gain)
    registry.register(mute)

    capabilities = registry.all()

    assert isinstance(capabilities, tuple)
    assert capabilities == (gain, mute)


def test_names_returns_tuple():
    registry = CapabilityRegistry()

    registry.register(Capability(name="gain"))
    registry.register(Capability(name="mute"))

    names = registry.names()

    assert isinstance(names, tuple)
    assert names == ("gain", "mute")


def test_len():
    registry = CapabilityRegistry()

    registry.register(Capability(name="gain"))
    registry.register(Capability(name="mute"))

    assert len(registry) == 2


def test_contains():
    registry = CapabilityRegistry()

    registry.register(Capability(name="gain"))

    assert "gain" in registry
    assert "mute" not in registry


def test_repr():
    registry = CapabilityRegistry()

    registry.register(Capability(name="gain"))

    representation = repr(registry)

    assert "CapabilityRegistry" in representation
    assert "count=1" in representation
