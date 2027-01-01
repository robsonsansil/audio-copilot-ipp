"""
Tests for Behringer capability model.
"""

from dataclasses import FrozenInstanceError

import pytest

from src.official_drivers.behringer.capabilities.capability import (
    BehringerCapability,
)


def test_create_capability():
    """Valida a criação da capacidade."""

    capability = BehringerCapability(
        name="gain",
        description="Gain control",
    )

    assert capability.name == "gain"
    assert capability.description == "Gain control"
    assert capability.supported is True
    assert capability.experimental is False


def test_default_values():
    """Valida os valores padrão."""

    capability = BehringerCapability(
        name="mute",
    )

    assert capability.description == ""
    assert capability.supported is True
    assert capability.experimental is False


def test_custom_flags():
    """Valida as flags personalizadas."""

    capability = BehringerCapability(
        name="auto_mix",
        supported=False,
        experimental=True,
    )

    assert capability.supported is False
    assert capability.experimental is True


def test_repr():
    """Valida a representação textual."""

    capability = BehringerCapability(
        name="eq",
    )

    assert repr(capability) == (
        "BehringerCapability("
        "name='eq', "
        "supported=True)"
    )


def test_frozen():
    """Valida que o dataclass é imutável."""

    capability = BehringerCapability(
        name="pan",
    )

    with pytest.raises(FrozenInstanceError):
        capability.name = "gain"
