"""
Tests for Behringer Official Plugin.
"""

from src.official_drivers.behringer.metadata import (
    BEHRINGER_METADATA,
)
from src.official_drivers.behringer.plugin import (
    BEHRINGER_PLUGIN,
    BehringerOfficialPlugin,
)


def test_plugin_instance():
    """Plugin deve ser uma instância da classe."""

    assert isinstance(
        BEHRINGER_PLUGIN,
        BehringerOfficialPlugin,
    )


def test_metadata():
    """Valida o metadata do plugin."""

    assert BEHRINGER_PLUGIN.metadata is BEHRINGER_METADATA


def test_plugin_id():
    """Valida o plugin_id."""

    assert BEHRINGER_PLUGIN.plugin_id == "behringer"


def test_manufacturer():
    """Valida o fabricante."""

    assert BEHRINGER_PLUGIN.manufacturer == "Behringer"


def test_plugin_name():
    """Valida o nome do plugin."""

    assert (
        BEHRINGER_PLUGIN.plugin_name
        == "Behringer Official Driver Plugin"
    )


def test_version():
    """Valida a versão."""

    assert BEHRINGER_PLUGIN.version == "1.0.0"


def test_framework_version():
    """Valida a versão do framework."""

    assert (
        BEHRINGER_PLUGIN.framework_version
        == "1.0.0"
    )


def test_description():
    """Valida a descrição."""

    assert (
        BEHRINGER_PLUGIN.description
        == BEHRINGER_METADATA.description
    )


def test_supported_families():
    """Valida as famílias suportadas."""

    assert (
        BEHRINGER_PLUGIN.supported_families
        == BEHRINGER_METADATA.supported_families
    )


def test_supported_models():
    """Valida os modelos suportados."""

    assert (
        BEHRINGER_PLUGIN.supported_models
        == BEHRINGER_METADATA.supported_models
    )


def test_enabled():
    """Valida se o plugin está habilitado."""

    assert BEHRINGER_PLUGIN.enabled is True


def test_official():
    """Valida se o plugin é oficial."""

    assert BEHRINGER_PLUGIN.official is True


def test_initialize():
    """initialize() não deve gerar exceção."""

    assert BEHRINGER_PLUGIN.initialize() is None


def test_shutdown():
    """shutdown() não deve gerar exceção."""

    assert BEHRINGER_PLUGIN.shutdown() is None


def test_repr():
    """Valida a representação textual."""

    representation = repr(BEHRINGER_PLUGIN)

    assert "BehringerOfficialPlugin" in representation
    assert "behringer" in representation
    assert "1.0.0" in representation
