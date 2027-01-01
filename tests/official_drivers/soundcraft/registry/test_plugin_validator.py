"""
Audio Copilot

Official Driver Plugin
Soundcraft

Tests for plugin validator.
"""

from official_driver_framework.registry.plugin_validator import (
    PluginValidator,
)

from src.official_drivers.soundcraft.plugin import (
    SoundcraftPlugin,
)
from src.official_drivers.soundcraft.registry.plugin_validator import (
    SoundcraftPluginValidator,
)


def test_default_values() -> None:
    """
    Deve criar o validador corretamente.
    """

    validator = SoundcraftPluginValidator()

    assert isinstance(
        validator,
        PluginValidator,
    )


def test_validate_success() -> None:
    """
    Deve validar um plugin válido.
    """

    validator = SoundcraftPluginValidator()
    plugin = SoundcraftPlugin()

    assert validator.validate(plugin) is True


def test_validate_or_raise_success() -> None:
    """
    Não deve lançar exceção para plugins válidos.
    """

    validator = SoundcraftPluginValidator()
    plugin = SoundcraftPlugin()

    validator.validate_or_raise(plugin)


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """

    validator = SoundcraftPluginValidator()

    representation = repr(validator)

    assert "SoundcraftPluginValidator" in representation

