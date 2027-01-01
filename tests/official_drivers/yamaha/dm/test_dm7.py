"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for DM7 console.
"""

from src.official_drivers.yamaha.common.dm_base import (
    DMBase,
)
from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)
from src.official_drivers.yamaha.dm.dm7 import (
    DM7,
)


def test_default_values():
    dm7 = DM7()

    assert isinstance(dm7, DMBase)
    assert dm7.manufacturer == MANUFACTURER
    assert dm7.family == "DM Series"
    assert dm7.model == "DM7"


def test_model_name():
    dm7 = DM7()

    assert dm7.model_name() == "DM7"


def test_supports_model():
    dm7 = DM7()

    assert dm7.supports_model() is True


def test_inherited_methods():
    dm7 = DM7()

    assert dm7.family_name() == "DM Series"
    assert dm7.supports_dante() is False
    assert dm7.supports_remote_control() is False


def test_repr():
    dm7 = DM7()

    expected = (
        "DM7("
        "manufacturer='Yamaha', "
        "family='DM Series', "
        "model='DM7')"
    )

    assert repr(dm7) == expected

