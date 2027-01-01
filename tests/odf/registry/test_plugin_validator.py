"""
Audio Copilot

Official Driver Framework

Tests for Plugin Validator.
"""

from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
)
from official_driver_framework.registry.plugin_validator import (
    PluginValidator,
)


TEST_METADATA = OfficialDriverMetadata(
    plugin_id="test",
    plugin_name="Test Plugin",
    manufacturer="Audio Copilot",
)


class DummyPlugin(OfficialDriverPlugin):
    """
    Plugin concreto utilizado apenas durante os testes.
    """

    def __init__(
        self,
        metadata: OfficialDriverMetadata = TEST_METADATA,
    ) -> None:
        super().__init__(metadata=metadata)

    def _do_load(self) -> None:
        pass

    def _do_unload(self) -> None:
        pass


def test_validate_success() -> None:
    """
    Deve validar um plugin válido.
    """
    validator = PluginValidator()
    plugin = DummyPlugin()

    assert validator.validate(plugin) is True


def test_validate_metadata_failure() -> None:
    """
    Deve rejeitar metadados inválidos.
    """
    metadata = OfficialDriverMetadata(
        plugin_id="",
        plugin_name="",
        manufacturer="",
    )

    validator = PluginValidator()
    plugin = DummyPlugin(metadata=metadata)

    assert validator.validate(plugin) is False


def test_validate_or_raise_success() -> None:
    """
    Não deve lançar exceção para plugins válidos.
    """
    validator = PluginValidator()
    plugin = DummyPlugin()

    validator.validate_or_raise(plugin)


def test_validate_or_raise_failure() -> None:
    """
    Deve lançar exceção para plugins inválidos.
    """
    metadata = OfficialDriverMetadata(
        plugin_id="",
        plugin_name="",
        manufacturer="",
    )

    validator = PluginValidator()
    plugin = DummyPlugin(metadata=metadata)

    try:
        validator.validate_or_raise(plugin)
        assert False
    except ValueError:
        assert True


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """
    validator = PluginValidator()

    representation = repr(validator)

    assert "PluginValidator" in representation

