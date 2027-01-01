"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for DM3 console.
"""

from src.official_drivers.yamaha.common.dm_base import (
    DMBase,
)
from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)
from src.official_drivers.yamaha.dm.dm3 import (
    DM3,
)


def test_default_values():
    dm3 = DM3()

    assert isinstance(dm3, DMBase)
    assert dm3.manufacturer == MANUFACTURER
    assert dm3.family == "DM Series"
    assert dm3.model == "DM3"


def test_model_name():
    dm3 = DM3()

    assert dm3.model_name() == "DM3"


def test_supports_model():
    dm3 = DM3()

    assert dm3.supports_model() is True


def test_inherited_methods():
    dm3 = DM3()

    assert dm3.family_name() == "DM Series"
    assert dm3.supports_dante() is False
    assert dm3.supports_remote_control() is False


def test_repr():
    dm3 = DM3()

    expected = (
        "DM3("
        "manufacturer='Yamaha', "
        "family='DM Series', "
        "model='DM3')"
    )

    assert repr(dm3) == expected

