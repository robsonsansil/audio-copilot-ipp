"""
Tests for Behringer Plugin Validator.
"""

from dataclasses import replace

from src.official_drivers.behringer.metadata import (
    BEHRINGER_METADATA,
)
from src.official_drivers.behringer.plugin import (
    BEHRINGER_PLUGIN,
    BehringerOfficialPlugin,
)
from src.official_drivers.behringer.registry.plugin_validator import (
    BehringerPluginValidator,
)


class DummyPlugin(BehringerOfficialPlugin):
    """Plugin utilizado para testes."""

    def __init__(self, metadata):
        self._metadata = metadata

    @property
    def metadata(self):
        return self._metadata


def test_validator_instance():
    """Validator deve ser criado corretamente."""

    validator = BehringerPluginValidator()

    assert isinstance(
        validator,
        BehringerPluginValidator,
    )


def test_validate_valid_plugin():
    """Plugin oficial deve ser considerado válido."""

    validator = BehringerPluginValidator()

    assert validator.validate(BEHRINGER_PLUGIN) is True


def test_invalid_empty_plugin_id():
    """plugin_id vazio deve ser inválido."""

    validator = BehringerPluginValidator()

    metadata = replace(
        BEHRINGER_METADATA,
        plugin_id="",
    )

    assert validator.validate(DummyPlugin(metadata)) is False


def test_invalid_none_plugin_name():
    """plugin_name None deve ser inválido."""

    validator = BehringerPluginValidator()

    metadata = replace(
        BEHRINGER_METADATA,
        plugin_name=None,
    )

    assert validator.validate(DummyPlugin(metadata)) is False


def test_invalid_empty_supported_families():
    """Famílias vazias devem ser inválidas."""

    validator = BehringerPluginValidator()

    metadata = replace(
        BEHRINGER_METADATA,
        supported_families=(),
    )

    assert validator.validate(DummyPlugin(metadata)) is False


def test_invalid_empty_supported_models():
    """Modelos vazios devem ser inválidos."""

    validator = BehringerPluginValidator()

    metadata = replace(
        BEHRINGER_METADATA,
        supported_models=(),
    )

    assert validator.validate(DummyPlugin(metadata)) is False


def test_invalid_disabled_plugin():
    """Plugin desabilitado deve ser inválido."""

    validator = BehringerPluginValidator()

    metadata = replace(
        BEHRINGER_METADATA,
        enabled=False,
    )

    assert validator.validate(DummyPlugin(metadata)) is False


def test_invalid_unofficial_plugin():
    """Plugin não oficial deve ser inválido."""

    validator = BehringerPluginValidator()

    metadata = replace(
        BEHRINGER_METADATA,
        official=False,
    )

    assert validator.validate(DummyPlugin(metadata)) is False


def test_invalid_blank_manufacturer():
    """Manufacturer em branco deve ser inválido."""

    validator = BehringerPluginValidator()

    metadata = replace(
        BEHRINGER_METADATA,
        manufacturer="   ",
    )

    assert validator.validate(DummyPlugin(metadata)) is False


def test_required_fields_definition():
    """Valida os campos obrigatórios."""

    validator = BehringerPluginValidator()

    assert validator.REQUIRED_FIELDS == (
        "plugin_id",
        "manufacturer",
        "plugin_name",
        "version",
        "framework_version",
        "supported_families",
        "supported_models",
    )
