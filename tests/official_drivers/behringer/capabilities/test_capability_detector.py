"""
Tests for Behringer capability detector.
"""

from src.official_drivers.behringer.capabilities.capability import (
    BehringerCapability,
)
from src.official_drivers.behringer.capabilities.capability_detector import (
    BehringerCapabilityDetector,
)
from src.official_drivers.behringer.capabilities.capability_registry import (
    BehringerCapabilityRegistry,
)
from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


def test_detector_uses_registry():
    """Valida que o detector utiliza o registro informado."""

    registry = BehringerCapabilityRegistry()

    detector = BehringerCapabilityDetector(
        registry=registry,
    )

    assert detector.registry is registry


def test_detect_empty_registry():
    """Valida detecção quando não existem capacidades."""

    registry = BehringerCapabilityRegistry()

    detector = BehringerCapabilityDetector(
        registry=registry,
    )

    console = ConsoleInfo(model="X32")

    assert detector.detect(console) == []


def test_detect_registered_capabilities():
    """Valida detecção das capacidades registradas."""

    registry = BehringerCapabilityRegistry()

    gain = BehringerCapability(name="gain")
    mute = BehringerCapability(name="mute")

    registry.register(gain)
    registry.register(mute)

    detector = BehringerCapabilityDetector(
        registry=registry,
    )

    console = ConsoleInfo(model="X32")

    capabilities = detector.detect(console)

    assert len(capabilities) == 2
    assert gain in capabilities
    assert mute in capabilities


def test_detect_returns_copy():
    """A lista retornada não deve alterar o registro."""

    registry = BehringerCapabilityRegistry()

    capability = BehringerCapability(name="eq")

    registry.register(capability)

    detector = BehringerCapabilityDetector(
        registry=registry,
    )

    console = ConsoleInfo(model="X32")

    capabilities = detector.detect(console)
    capabilities.clear()

    assert registry.count == 1
    assert registry.get("eq") is capability


def test_supports_existing_capability():
    """Valida capacidade suportada."""

    registry = BehringerCapabilityRegistry()

    registry.register(
        BehringerCapability(name="gain")
    )

    detector = BehringerCapabilityDetector(
        registry=registry,
    )

    console = ConsoleInfo(model="X32")

    assert detector.supports(console, "gain") is True


def test_supports_unknown_capability():
    """Valida capacidade inexistente."""

    registry = BehringerCapabilityRegistry()

    registry.register(
        BehringerCapability(name="gain")
    )

    detector = BehringerCapabilityDetector(
        registry=registry,
    )

    console = ConsoleInfo(model="X32")

    assert detector.supports(console, "mute") is False


def test_supports_empty_registry():
    """Valida supports com registro vazio."""

    registry = BehringerCapabilityRegistry()

    detector = BehringerCapabilityDetector(
        registry=registry,
    )

    console = ConsoleInfo(model="X32")

    assert detector.supports(console, "gain") is False
