"""
Testes do PluginValidator.
"""

from dataclasses import replace

import pytest

from official_driver_framework.registry import PluginValidator
from src.official_drivers.soundcraft.plugin_contract import (
    SoundcraftPlugin,
)


def test_validate_returns_true_for_valid_plugin() -> None:
    validator = PluginValidator()
    plugin = SoundcraftPlugin()

    assert validator.validate(plugin) is True


def test_validate_or_raise_accepts_valid_plugin() -> None:
    validator = PluginValidator()
    plugin = SoundcraftPlugin()

    validator.validate_or_raise(plugin)


def test_validate_returns_false_when_plugin_id_is_empty() -> None:
    validator = PluginValidator()
    plugin = SoundcraftPlugin()

    plugin._metadata = replace(
        plugin.metadata,
        plugin_id="",
    )

    assert validator.validate(plugin) is False


def test_validate_returns_false_when_manufacturer_is_empty() -> None:
    validator = PluginValidator()
    plugin = SoundcraftPlugin()

    plugin._metadata = replace(
        plugin.metadata,
        manufacturer="",
    )

    assert validator.validate(plugin) is False


def test_validate_returns_false_when_version_is_empty() -> None:
    validator = PluginValidator()
    plugin = SoundcraftPlugin()

    plugin._metadata = replace(
        plugin.metadata,
        version="",
    )

    assert validator.validate(plugin) is False


def test_validate_returns_false_when_framework_version_is_empty() -> None:
    validator = PluginValidator()
    plugin = SoundcraftPlugin()

    plugin._metadata = replace(
        plugin.metadata,
        framework_version="",
    )

    assert validator.validate(plugin) is False


def test_validate_or_raise_raises_for_invalid_plugin() -> None:
    validator = PluginValidator()
    plugin = SoundcraftPlugin()

    plugin._metadata = replace(
        plugin.metadata,
        plugin_id="",
    )

    with pytest.raises(ValueError):
        validator.validate_or_raise(plugin)
