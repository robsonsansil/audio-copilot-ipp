"""
Tests for Soundcraft constants.
"""

from src.official_drivers.soundcraft.constants import (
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
    assert PLUGIN_ID == "soundcraft"


def test_plugin_name() -> None:
    assert PLUGIN_NAME == "Soundcraft Official Driver Plugin"


def test_manufacturer() -> None:
    assert MANUFACTURER == "Soundcraft"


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
        "Ui",
        "Vi",
        "Si",
    )


def test_supported_models_quantity() -> None:
    assert len(SUPPORTED_MODELS) == 13


def test_supported_models_contains_ui24r() -> None:
    assert "Ui24R" in SUPPORTED_MODELS


def test_supported_models_contains_vi7000() -> None:
    assert "Vi7000" in SUPPORTED_MODELS


def test_supported_models_contains_si_impact() -> None:
    assert "Si Impact" in SUPPORTED_MODELS


def test_models_are_unique() -> None:
    assert len(SUPPORTED_MODELS) == len(set(SUPPORTED_MODELS))


def test_families_are_unique() -> None:
    assert len(SUPPORTED_FAMILIES) == len(set(SUPPORTED_FAMILIES))


def test_exports() -> None:
    from src.official_drivers.soundcraft import constants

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

