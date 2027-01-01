"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for TF Series base.
"""

from src.official_drivers.yamaha.common.tf_base import (
    TFBase,
)
from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)


def test_default_values():
    tf = TFBase()

    assert tf.manufacturer == MANUFACTURER
    assert tf.family == "TF Series"


def test_family_name():
    tf = TFBase()

    assert tf.family_name() == "TF Series"


def test_supports_dante():
    tf = TFBase()

    assert tf.supports_dante() is False


def test_supports_remote_control():
    tf = TFBase()

    assert tf.supports_remote_control() is False


def test_repr():
    tf = TFBase()

    expected = (
        "TFBase("
        "manufacturer='Yamaha', "
        "family='TF Series')"
    )

    assert repr(tf) == expected

