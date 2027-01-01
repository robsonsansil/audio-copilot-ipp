"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for DM Series base.
"""

from src.official_drivers.yamaha.common.dm_base import (
    DMBase,
)
from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)


def test_default_values():
    dm = DMBase()

    assert dm.manufacturer == MANUFACTURER
    assert dm.family == "DM Series"


def test_family_name():
    dm = DMBase()

    assert dm.family_name() == "DM Series"


def test_supports_dante():
    dm = DMBase()

    assert dm.supports_dante() is False


def test_supports_remote_control():
    dm = DMBase()

    assert dm.supports_remote_control() is False


def test_repr():
    dm = DMBase()

    expected = (
        "DMBase("
        "manufacturer='Yamaha', "
        "family='DM Series')"
    )

    assert repr(dm) == expected

