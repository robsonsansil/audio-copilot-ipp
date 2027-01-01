"""
Tests for Behringer constants.
"""

from src.official_drivers.behringer.constants import (
    MANUFACTURER,
    PLUGIN_ID,
    PLUGIN_NAME,
    PLUGIN_VERSION,
    PORT,
    PROTOCOL,
    SUPPORTED_FAMILIES,
    SUPPORTED_MODELS,
    SUPPORTED_PROTOCOLS,
    TIMEOUT_SECONDS,
)


def test_plugin_id() -> None:
    assert PLUGIN_ID == "behringer"


def test_plugin_name() -> None:
    assert PLUGIN_NAME == "Behringer Official Driver Plugin"


def test_manufacturer() -> None:
    assert MANUFACTURER == "Behringer"


def test_plugin_version() -> None:
    assert PLUGIN_VERSION == "1.0.0"


def test_protocol() -> None:
    assert isinstance(PROTOCOL, str)
    assert PROTOCOL


def test_supported_protocols() -> None:
    assert isinstance(SUPPORTED_PROTOCOLS, tuple)
    assert len(SUPPORTED_PROTOCOLS) > 0


def test_port() -> None:
    assert PORT is None or isinstance(PORT, int)


def test_timeout() -> None:
    assert isinstance(TIMEOUT_SECONDS, (int, float))
    assert TIMEOUT_SECONDS > 0


def test_supported_families() -> None:
    assert SUPPORTED_FAMILIES == (
        "X32",
    )


def test_supported_models_quantity() -> None:
    assert len(SUPPORTED_MODELS) == 5


def test_supported_models_contains_x32() -> None:
    assert "X32" in SUPPORTED_MODELS


def test_supported_models_contains_x32_compact() -> None:
    assert "X32 Compact" in SUPPORTED_MODELS


def test_supported_models_contains_x32_core() -> None:
    assert "X32 Core" in SUPPORTED_MODELS


def test_models_are_unique() -> None:
    assert len(SUPPORTED_MODELS) == len(set(SUPPORTED_MODELS))


def test_families_are_unique() -> None:
    assert len(SUPPORTED_FAMILIES) == len(set(SUPPORTED_FAMILIES))


def test_exports() -> None:
    from src.official_drivers.behringer import constants

    expected = {
        "MANUFACTURER",
        "PLUGIN_ID",
        "PLUGIN_NAME",
        "PLUGIN_VERSION",
        "PORT",
        "PROTOCOL",
        "SUPPORTED_FAMILIES",
        "SUPPORTED_MODELS",
        "SUPPORTED_PROTOCOLS",
        "TIMEOUT_SECONDS",
    }

    assert set(constants.__all__) == expected

