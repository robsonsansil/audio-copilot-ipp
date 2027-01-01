"""
Tests for Allen & Heath Plugin Validator.
"""

from official_driver_framework.registry.plugin_validator import (
    PluginValidator,
)

from src.official_drivers.allen_heath.plugin import (
    AllenHeathPlugin,
)
from src.official_drivers.allen_heath.registry.plugin_validator import (
    AllenHeathPluginValidator,
)


def test_default_values() -> None:
    """
    Deve criar o validador corretamente.
    """

    validator = AllenHeathPluginValidator()

    assert isinstance(
        validator,
        PluginValidator,
    )


def test_validate_success() -> None:
    """
    Deve validar um plugin válido.
    """

    validator = AllenHeathPluginValidator()
    plugin = AllenHeathPlugin()

    assert validator.validate(plugin)


def test_validate_or_raise_success() -> None:
    """
    Não deve lançar exceção para plugins válidos.
    """

    validator = AllenHeathPluginValidator()
    plugin = AllenHeathPlugin()

    validator.validate_or_raise(plugin)


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """

    validator = AllenHeathPluginValidator()

    representation = repr(validator)

    assert (
        "AllenHeathPluginValidator"
        in representation
    )

