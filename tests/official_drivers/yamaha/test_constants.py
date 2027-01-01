"""
Tests for Yamaha Official Driver Plugin constants.
"""

from src.official_drivers.yamaha.constants import (
    DEFAULT_PROTOCOL,
    MANUFACTURER,
    PLUGIN_ID,
    PLUGIN_NAME,
    PLUGIN_VERSION,
    SUPPORTED_FAMILIES,
    SUPPORTED_MODELS,
    SUPPORTED_PROTOCOLS,
)


def test_manufacturer():
    assert MANUFACTURER == "Yamaha"


def test_plugin_name():
    assert PLUGIN_NAME == "Yamaha Official Driver Plugin"


def test_plugin_id():
    assert PLUGIN_ID == "yamaha"


def test_plugin_version():
    assert PLUGIN_VERSION == "1.0.0"


def test_default_protocol():
    assert DEFAULT_PROTOCOL == "Yamaha Console Protocol"


def test_supported_protocols():
    assert SUPPORTED_PROTOCOLS == (
        "Yamaha Console Protocol",
    )


def test_supported_families():
    assert SUPPORTED_FAMILIES == (
        "DM Series",
        "TF Series",
        "QL Series",
        "CL Series",
        "Rivage PM Series",
    )


def test_supported_models():
    assert SUPPORTED_MODELS == (
        "DM3",
        "DM7",
        "TF1",
        "TF3",
        "TF5",
        "TF-Rack",
        "QL1",
        "QL5",
        "CL1",
        "CL3",
        "CL5",
        "PM3",
        "PM5",
        "PM7",
        "PM10",
    )


def test_supported_protocols_is_tuple():
    assert isinstance(SUPPORTED_PROTOCOLS, tuple)


def test_supported_families_is_tuple():
    assert isinstance(SUPPORTED_FAMILIES, tuple)


def test_supported_models_is_tuple():
    assert isinstance(SUPPORTED_MODELS, tuple)


def test_supported_models_length():
    assert len(SUPPORTED_MODELS) == 15


def test_supported_families_length():
    assert len(SUPPORTED_FAMILIES) == 5


def test_supported_protocols_length():
    assert len(SUPPORTED_PROTOCOLS) == 1

