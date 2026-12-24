"""
Tests for Soundcraft Official Driver Plugin.
"""

from src.official_drivers.soundcraft.metadata import (
    SOUNDCRAFT_METADATA,
)
from src.official_drivers.soundcraft.plugin import (
    SoundcraftPlugin,
)


def test_plugin_instance():
    """Plugin deve ser instanciado corretamente."""

    plugin = SoundcraftPlugin()

    assert isinstance(plugin, SoundcraftPlugin)


def test_metadata():
    """Valida o objeto de metadata."""

    plugin = SoundcraftPlugin()

    assert plugin.metadata is SOUNDCRAFT_METADATA


def test_plugin_id():
    """Valida o identificador do plugin."""

    plugin = SoundcraftPlugin()

    assert plugin.plugin_id == "soundcraft"


def test_manufacturer():
    """Valida o fabricante."""

    plugin = SoundcraftPlugin()

    assert plugin.manufacturer == "Soundcraft"


def test_version():
    """Valida a versão."""

    plugin = SoundcraftPlugin()

    assert plugin.version == "1.0.0"


def test_framework_version():
    """Valida a versão do framework."""

    plugin = SoundcraftPlugin()

    assert plugin.framework_version == "1.0.0"


def test_supported_families():
    """Valida as famílias suportadas."""

    plugin = SoundcraftPlugin()

    assert plugin.supported_families == (
        "Ui",
        "Vi",
        "Si",
    )


def test_supported_models():
    """Valida os modelos suportados."""

    plugin = SoundcraftPlugin()

    assert len(plugin.supported_models) == 13

    assert "Ui24R" in plugin.supported_models
    assert "Vi5000" in plugin.supported_models
    assert "Si Compact" in plugin.supported_models


def test_enabled():
    """Plugin deve iniciar habilitado."""

    plugin = SoundcraftPlugin()

    assert plugin.enabled is True


def test_official():
    """Plugin deve ser oficial."""

    plugin = SoundcraftPlugin()

    assert plugin.official is True


def test_initialize():
    """initialize() não deve lançar exceção."""

    plugin = SoundcraftPlugin()

    assert plugin.initialize() is None


def test_shutdown():
    """shutdown() não deve lançar exceção."""

    plugin = SoundcraftPlugin()

    assert plugin.shutdown() is None


def test_repr():
    """Valida a representação textual."""

    plugin = SoundcraftPlugin()

    representation = repr(plugin)

    assert "SoundcraftPlugin" in representation
    assert "soundcraft" in representation
    assert "1.0.0" in representation