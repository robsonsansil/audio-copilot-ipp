"""
Tests for Plugin Validator.

Audio Copilot
"""

import pytest

from src.official_drivers.soundcraft.plugin import SoundcraftPlugin
from src.official_drivers.soundcraft.registry.plugin_validator import (
    PluginValidator,
)


def test_required_attributes_constant() -> None:
    validator = PluginValidator()

    assert validator.REQUIRED_ATTRIBUTES == (
        "plugin_id",
        "manufacturer",
        "version",
        "framework_version",
        "supported_families",
        "supported_models",
        "enabled",
        "official",
    )


def test_validate_returns_true_for_valid_plugin() -> None:
    validator = PluginValidator()
    plugin = SoundcraftPlugin()

    assert validator.validate(plugin) is True


def test_validate_or_raise_does_not_raise_for_valid_plugin() -> None:
    validator = PluginValidator()
    plugin = SoundcraftPlugin()

    validator.validate_or_raise(plugin)


def test_validate_returns_false_when_plugin_id_is_empty() -> None:
    validator = PluginValidator()

    class InvalidPlugin(SoundcraftPlugin):
        @property
        def plugin_id(self) -> str:
            return ""

    assert validator.validate(InvalidPlugin()) is False


def test_validate_returns_false_when_manufacturer_is_empty() -> None:
    validator = PluginValidator()

    class InvalidPlugin(SoundcraftPlugin):
        @property
        def manufacturer(self) -> str:
            return ""

    assert validator.validate(InvalidPlugin()) is False


def test_validate_returns_false_when_version_is_empty() -> None:
    validator = PluginValidator()

    class InvalidPlugin(SoundcraftPlugin):
        @property
        def version(self) -> str:
            return ""

    assert validator.validate(InvalidPlugin()) is False


def test_validate_returns_false_when_framework_version_is_empty() -> None:
    validator = PluginValidator()

    class InvalidPlugin(SoundcraftPlugin):
        @property
        def framework_version(self) -> str:
            return ""

    assert validator.validate(InvalidPlugin()) is False


def test_validate_returns_false_when_supported_families_is_not_tuple() -> None:
    validator = PluginValidator()

    class InvalidPlugin(SoundcraftPlugin):
        @property
        def supported_families(self):  # type: ignore[override]
            return ["Ui", "Vi", "Si"]

    assert validator.validate(InvalidPlugin()) is False


def test_validate_returns_false_when_supported_models_is_not_tuple() -> None:
    validator = PluginValidator()

    class InvalidPlugin(SoundcraftPlugin):
        @property
        def supported_models(self):  # type: ignore[override]
            return ["Ui24R"]

    assert validator.validate(InvalidPlugin()) is False


def test_validate_returns_false_when_required_attribute_is_missing() -> None:
    validator = PluginValidator()

    class InvalidPlugin:
        plugin_id = "soundcraft"
        manufacturer = "Soundcraft"
        version = "1.0.0"

    assert validator.validate(InvalidPlugin()) is False


def test_validate_or_raise_raises_value_error_for_invalid_plugin() -> None:
    validator = PluginValidator()

    class InvalidPlugin(SoundcraftPlugin):
        @property
        def plugin_id(self) -> str:
            return ""

    with pytest.raises(
        ValueError,
        match="Invalid Soundcraft Official Driver Plugin.",
    ):
        validator.validate_or_raise(InvalidPlugin())


def test_validate_returns_boolean() -> None:
    validator = PluginValidator()
    plugin = SoundcraftPlugin()

    result = validator.validate(plugin)

    assert isinstance(result, bool)