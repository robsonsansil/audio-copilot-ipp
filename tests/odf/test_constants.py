"""
Testes para official_driver_framework.constants.
"""

from official_driver_framework.constants import (
    DEFAULT_LOGGER_NAME,
    DEFAULT_PLUGIN_VERSION,
    DEFAULT_PORT,
    DEFAULT_PROTOCOL,
    DEFAULT_SUPPORTED_PROTOCOLS,
    DEFAULT_TIMEOUT_SECONDS,
    FRAMEWORK_CONTRACT_VERSION,
    FRAMEWORK_NAME,
    FRAMEWORK_VERSION,
    PLUGIN_STATE_LOADED,
    PLUGIN_STATE_UNLOADED,
    __all__,
)


def test_framework_name():
    assert FRAMEWORK_NAME == "Official Driver Framework"


def test_framework_version():
    assert FRAMEWORK_VERSION == "2.0.0"


def test_framework_contract_version():
    assert FRAMEWORK_CONTRACT_VERSION == 2


def test_default_protocol():
    assert DEFAULT_PROTOCOL == "TCP"


def test_default_supported_protocols():
    assert isinstance(DEFAULT_SUPPORTED_PROTOCOLS, tuple)
    assert DEFAULT_SUPPORTED_PROTOCOLS == ("TCP",)


def test_default_timeout():
    assert DEFAULT_TIMEOUT_SECONDS == 5.0


def test_default_port():
    assert DEFAULT_PORT is None


def test_default_plugin_version():
    assert DEFAULT_PLUGIN_VERSION == "1.0.0"


def test_default_logger_name():
    assert DEFAULT_LOGGER_NAME == "official_driver_framework"


def test_plugin_states():
    assert PLUGIN_STATE_UNLOADED == "unloaded"
    assert PLUGIN_STATE_LOADED == "loaded"


def test_exports():
    expected = {
        "DEFAULT_LOGGER_NAME",
        "DEFAULT_PLUGIN_VERSION",
        "DEFAULT_PORT",
        "DEFAULT_PROTOCOL",
        "DEFAULT_SUPPORTED_PROTOCOLS",
        "DEFAULT_TIMEOUT_SECONDS",
        "FRAMEWORK_CONTRACT_VERSION",
        "FRAMEWORK_NAME",
        "FRAMEWORK_VERSION",
        "PLUGIN_STATE_LOADED",
        "PLUGIN_STATE_UNLOADED",
    }

    assert set(__all__) == expected


def test_timeout_is_positive():
    assert DEFAULT_TIMEOUT_SECONDS > 0


def test_supported_protocols_contains_default():
    assert DEFAULT_PROTOCOL in DEFAULT_SUPPORTED_PROTOCOLS


def test_supported_protocols_are_unique():
    assert len(DEFAULT_SUPPORTED_PROTOCOLS) == len(
        set(DEFAULT_SUPPORTED_PROTOCOLS)
    )

