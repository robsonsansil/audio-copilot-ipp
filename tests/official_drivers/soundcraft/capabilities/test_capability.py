"""
Tests for Capability.
"""

from src.official_drivers.soundcraft.capabilities.capability import Capability


def test_create_capability():
    capability = Capability(name="gain")

    assert capability.name == "gain"
    assert capability.description == ""
    assert capability.supported is True
    assert capability.category == "general"
    assert capability.aliases == ()


def test_enabled_property():
    capability = Capability(
        name="mute",
        supported=True,
    )

    assert capability.enabled is True

    capability.disable()

    assert capability.enabled is False


def test_supports_exact_name():
    capability = Capability(name="gain")

    assert capability.supports("gain") is True
    assert capability.supports("GAIN") is True
    assert capability.supports(" Gain ") is True


def test_supports_alias():
    capability = Capability(
        name="equalizer",
        aliases=("eq", "equaliser"),
    )

    assert capability.supports("eq") is True
    assert capability.supports("EQ") is True
    assert capability.supports("equaliser") is True


def test_supports_unknown_name():
    capability = Capability(
        name="gain",
        aliases=("preamp",),
    )

    assert capability.supports("mute") is False


def test_enable():
    capability = Capability(
        name="gain",
        supported=False,
    )

    capability.enable()

    assert capability.supported is True
    assert capability.enabled is True


def test_disable():
    capability = Capability(name="gain")

    capability.disable()

    assert capability.supported is False
    assert capability.enabled is False


def test_repr():
    capability = Capability(name="gain")

    representation = repr(capability)

    assert "Capability" in representation
    assert "gain" in representation
    assert "supported=True" in representation
