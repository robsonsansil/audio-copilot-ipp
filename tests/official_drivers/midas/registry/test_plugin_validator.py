"""
Audio Copilot

Official Driver Plugin
Midas

Tests for plugin validator.
"""

from src.official_drivers.midas.metadata import (
    MidasMetadata,
)
from src.official_drivers.midas.plugin import (
    MidasPlugin,
)
from src.official_drivers.midas.registry.plugin_validator import (
    MidasPluginValidator,
)


def test_default_values() -> None:
    """
    Deve criar o validador com os valores padrão.
    """

    validator = MidasPluginValidator()

    assert validator.minimum_api_version == "1.0.0"


def test_validate_valid_plugin() -> None:
    """
    Deve validar um plugin corretamente configurado.
    """

    validator = MidasPluginValidator()
    plugin = MidasPlugin()

    assert validator.validate(plugin) is True


def test_validate_metadata_success() -> None:
    """
    Deve validar metadados completos.
    """

    validator = MidasPluginValidator()
    plugin = MidasPlugin()

    assert validator.validate_metadata(plugin) is True


def test_validate_metadata_failure() -> None:
    """
    Deve reprovar metadados obrigatórios ausentes.
    """

    validator = MidasPluginValidator()

    plugin = MidasPlugin(
        metadata=MidasMetadata(
            plugin_name="",
        ),
    )

    assert validator.validate_metadata(plugin) is False


def test_validate_api_success() -> None:
    """
    Deve aceitar versões compatíveis do framework.
    """

    validator = MidasPluginValidator()
    plugin = MidasPlugin()

    assert validator.validate_api(plugin) is True


def test_validate_api_failure() -> None:
    """
    Deve rejeitar versões incompatíveis do framework.
    """

    validator = MidasPluginValidator(
        minimum_api_version="2.0.0",
    )

    plugin = MidasPlugin()

    assert validator.validate_api(plugin) is False


def test_validate_enabled_success() -> None:
    """
    Deve aceitar plugins habilitados.
    """

    validator = MidasPluginValidator()
    plugin = MidasPlugin()

    assert validator.validate_enabled(plugin) is True


def test_validate_enabled_failure() -> None:
    """
    Deve rejeitar plugins desabilitados.
    """

    validator = MidasPluginValidator()

    plugin = MidasPlugin(
        metadata=MidasMetadata(
            enabled=False,
        ),
    )

    assert validator.validate_enabled(plugin) is False


def test_validate_failure_when_disabled() -> None:
    """
    A validação completa deve falhar quando o plugin estiver
    desabilitado.
    """

    validator = MidasPluginValidator()

    plugin = MidasPlugin(
        metadata=MidasMetadata(
            enabled=False,
        ),
    )

    assert validator.validate(plugin) is False


def test_repr_contains_main_information() -> None:
    """
    O __repr__ deve conter as principais informações.
    """

    validator = MidasPluginValidator()

    representation = repr(validator)

    assert "MidasPluginValidator" in representation
    assert "minimum_api_version='1.0.0'" in representation
