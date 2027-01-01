"""
Tests for MidasCapabilityDetector.
"""

from src.official_drivers.midas.capabilities.capability import (
    MidasCapability,
)
from src.official_drivers.midas.capabilities.capability_detector import (
    MidasCapabilityDetector,
)
from src.official_drivers.midas.capabilities.capability_registry import (
    MidasCapabilityRegistry,
)
from src.official_drivers.midas.models.capability_info import (
    CapabilityInfo,
)


def create_capability(
    name: str = "Mute",
    *,
    supported: bool = True,
    enabled: bool = True,
) -> MidasCapability:
    """
    Cria uma capacidade para testes.
    """

    return MidasCapability(
        info=CapabilityInfo(
            name=name,
            category="Channel",
            supported=supported,
            enabled=enabled,
        ),
    )


def create_registry() -> MidasCapabilityRegistry:
    """
    Cria um registro para testes.
    """

    return MidasCapabilityRegistry()


def test_detect_registered_capability() -> None:
    """
    Deve detectar uma capacidade registrada.
    """

    registry = create_registry()

    registry.register(create_capability())

    detector = MidasCapabilityDetector(
        registry=registry,
    )

    result = detector.detect(
        CapabilityInfo(name="Mute"),
    )

    assert result is True


def test_detect_unknown_capability() -> None:
    """
    Deve retornar False para uma capacidade não registrada.
    """

    detector = MidasCapabilityDetector(
        registry=create_registry(),
    )

    result = detector.detect(
        CapabilityInfo(name="Gain"),
    )

    assert result is False


def test_is_supported() -> None:
    """
    Deve indicar que uma capacidade registrada é suportada.
    """

    registry = create_registry()

    registry.register(create_capability())

    detector = MidasCapabilityDetector(
        registry=registry,
    )

    assert detector.is_supported("Mute") is True


def test_is_supported_unknown() -> None:
    """
    Deve retornar False para uma capacidade inexistente.
    """

    detector = MidasCapabilityDetector(
        registry=create_registry(),
    )

    assert detector.is_supported("Unknown") is False


def test_available_count() -> None:
    """
    Deve retornar apenas as capacidades disponíveis.
    """

    registry = create_registry()

    registry.register(
        create_capability("Mute"),
    )

    registry.register(
        create_capability(
            "Gain",
            enabled=False,
        ),
    )

    registry.register(
        create_capability("EQ"),
    )

    detector = MidasCapabilityDetector(
        registry=registry,
    )

    assert detector.available_count() == 2


def test_repr() -> None:
    """
    Deve gerar uma representação textual.
    """

    registry = create_registry()

    registry.register(create_capability())

    detector = MidasCapabilityDetector(
        registry=registry,
    )

    representation = repr(detector)

    assert "MidasCapabilityDetector" in representation
    assert "registered=1" in representation
