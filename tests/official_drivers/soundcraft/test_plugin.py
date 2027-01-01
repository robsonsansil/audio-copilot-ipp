"""
Tests for Soundcraft Official Driver Plugin.
"""

from official_driver_framework.constants import (
    FRAMEWORK_CONTRACT_VERSION,
    FRAMEWORK_VERSION,
)

from src.official_drivers.soundcraft.metadata import (
    SOUNDCRAFT_METADATA,
)
from src.official_drivers.soundcraft.plugin import (
    SoundcraftPlugin,
)


def test_plugin_instance() -> None:
    """
    Plugin deve ser instanciado corretamente.
    """

    plugin = SoundcraftPlugin()

    assert isinstance(plugin, SoundcraftPlugin)


def test_metadata() -> None:
    """
    Valida o objeto de metadata.
    """

    plugin = SoundcraftPlugin()

    assert plugin.metadata is SOUNDCRAFT_METADATA


def test_plugin_id() -> None:
    """
    Valida o identificador do plugin.
    """

    plugin = SoundcraftPlugin()

    assert plugin.plugin_id == SOUNDCRAFT_METADATA.plugin_id


def test_plugin_name() -> None:
    """
    Valida o nome do plugin.
    """

    plugin = SoundcraftPlugin()

    assert plugin.plugin_name == SOUNDCRAFT_METADATA.plugin_name


def test_name() -> None:
    """
    Valida o alias name.
    """

    plugin = SoundcraftPlugin()

    assert plugin.name == plugin.plugin_name


def test_manufacturer() -> None:
    """
    Valida o fabricante.
    """

    plugin = SoundcraftPlugin()

    assert plugin.manufacturer == SOUNDCRAFT_METADATA.manufacturer


def test_version() -> None:
    """
    Valida a versão.
    """

    plugin = SoundcraftPlugin()

    assert plugin.version == SOUNDCRAFT_METADATA.version


def test_framework_version() -> None:
    """
    Valida a versão do framework.
    """

    plugin = SoundcraftPlugin()

    assert plugin.framework_version == FRAMEWORK_VERSION


def test_contract_version() -> None:
    """
    Valida a versão do contrato.
    """

    plugin = SoundcraftPlugin()

    assert (
        plugin.contract_version
        == FRAMEWORK_CONTRACT_VERSION
    )


def test_supported_families() -> None:
    """
    Valida as famílias suportadas.
    """

    plugin = SoundcraftPlugin()

    assert (
        plugin.supported_families
        == SOUNDCRAFT_METADATA.supported_families
    )


def test_supported_models() -> None:
    """
    Valida os modelos suportados.
    """

    plugin = SoundcraftPlugin()

    assert (
        plugin.supported_models
        == SOUNDCRAFT_METADATA.supported_models
    )


def test_enabled() -> None:
    """
    Plugin deve iniciar habilitado.
    """

    plugin = SoundcraftPlugin()

    assert plugin.enabled is True


def test_official() -> None:
    """
    Plugin deve ser oficial.
    """

    plugin = SoundcraftPlugin()

    assert plugin.official is True


def test_load() -> None:
    """
    Deve carregar o plugin.
    """

    plugin = SoundcraftPlugin()

    assert not plugin.loaded

    plugin.load()

    assert plugin.loaded
    assert plugin.is_loaded


def test_unload() -> None:
    """
    Deve descarregar o plugin.
    """

    plugin = SoundcraftPlugin()

    plugin.load()
    plugin.start()
    plugin.unload()

    assert not plugin.loaded
    assert not plugin.started


def test_start() -> None:
    """
    Deve iniciar o plugin.
    """

    plugin = SoundcraftPlugin()

    plugin.load()
    plugin.start()

    assert plugin.started
    assert plugin.is_started


def test_stop() -> None:
    """
    Deve interromper o plugin.
    """

    plugin = SoundcraftPlugin()

    plugin.load()
    plugin.start()
    plugin.stop()

    assert not plugin.started
    assert not plugin.is_started


def test_initialize() -> None:
    """
    initialize() deve carregar o plugin.
    """

    plugin = SoundcraftPlugin()

    plugin.initialize()

    assert plugin.loaded


def test_shutdown() -> None:
    """
    shutdown() deve parar e descarregar o plugin.
    """

    plugin = SoundcraftPlugin()

    plugin.load()
    plugin.start()
    plugin.shutdown()

    assert not plugin.loaded
    assert not plugin.started


def test_repr() -> None:
    """
    Valida a representação textual.
    """

    plugin = SoundcraftPlugin()

    representation = repr(plugin)

    assert "SoundcraftPlugin" in representation
    assert plugin.plugin_id in representation
    assert plugin.plugin_name in representation
    assert plugin.version in representation
    assert "loaded=False" in representation

