"""
Tests for Capability Detector.
"""

from src.official_drivers.soundcraft.capabilities.capability import Capability
from src.official_drivers.soundcraft.capabilities.capability_detector import (
    CapabilityDetector,
)
from src.official_drivers.soundcraft.capabilities.capability_registry import (
    CapabilityRegistry,
)


def test_create_detector():
    detector = CapabilityDetector()

    assert detector.count() == 0
    assert detector.detect() == ()


def test_registry_property():
    detector = CapabilityDetector()

    assert isinstance(detector.registry, CapabilityRegistry)


def test_register_capability():
    detector = CapabilityDetector()

    capability = Capability(name="gain")

    detector.register(capability)

    assert detector.count() == 1
    assert detector.registry.exists("gain")
    assert detector.registry.get("gain") is capability


def test_unregister_capability():
    detector = CapabilityDetector()

    detector.register(Capability(name="gain"))
    detector.unregister("gain")

    assert detector.count() == 0
    assert detector.registry.get("gain") is None


def test_unregister_unknown_capability():
    detector = CapabilityDetector()

    detector.unregister("unknown")

    assert detector.count() == 0


def test_detect_returns_registered_capabilities():
    detector = CapabilityDetector()

    gain = Capability(name="gain")
    mute = Capability(name="mute")

    detector.register(gain)
    detector.register(mute)

    capabilities = detector.detect()

    assert isinstance(capabilities, tuple)
    assert len(capabilities) == 2
    assert capabilities == (gain, mute)


def test_detect_returns_empty_tuple():
    detector = CapabilityDetector()

    assert detector.detect() == ()


def test_clear():
    detector = CapabilityDetector()

    detector.register(Capability(name="gain"))
    detector.register(Capability(name="mute"))

    detector.clear()

    assert detector.count() == 0
    assert detector.detect() == ()


def test_count():
    detector = CapabilityDetector()

    assert detector.count() == 0

    detector.register(Capability(name="gain"))

    assert detector.count() == 1

    detector.register(Capability(name="mute"))

    assert detector.count() == 2


def test_repr():
    detector = CapabilityDetector()

    detector.register(Capability(name="gain"))

    representation = repr(detector)

    assert "CapabilityDetector" in representation
    assert "capabilities=1" in representation
