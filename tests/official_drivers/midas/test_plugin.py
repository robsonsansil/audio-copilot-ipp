"""
Audio Copilot

Official Driver Plugin
Midas

Tests for plugin.
"""

from src.official_drivers.midas.metadata import (
    MidasPluginMetadata,
)
from src.official_drivers.midas.plugin import (
    MidasPlugin,
)


def test_default_values() -> None:
    """
    Deve criar o plugin com os valores padrão.
    """

    plugin = MidasPlugin()

    assert isinstance(
        plugin.metadata,
        MidasPluginMetadata,
    )
    assert plugin.loaded is False
    assert plugin.started is False


def test_load() -> None:
    """
    Deve carregar o plugin.
    """

    plugin = MidasPlugin()

    plugin.load()

    assert plugin.loaded is True
    assert plugin.is_loaded is True


def test_unload() -> None:
    """
    Deve descarregar o plugin.
    """

    plugin = MidasPlugin()

    plugin.load()
    plugin.start()

    plugin.unload()

    assert plugin.loaded is False
    assert plugin.started is False
    assert plugin.is_loaded is False
    assert plugin.is_started is False


def test_start_after_load() -> None:
    """
    Deve iniciar o plugin quando ele estiver carregado.
    """

    plugin = MidasPlugin()

    plugin.load()
    plugin.start()

    assert plugin.started is True
    assert plugin.is_started is True


def test_start_without_load() -> None:
    """
    Não deve iniciar um plugin que ainda não foi carregado.
    """

    plugin = MidasPlugin()

    plugin.start()

    assert plugin.started is False
    assert plugin.is_started is False


def test_stop() -> None:
    """
    Deve interromper o plugin.
    """

    plugin = MidasPlugin()

    plugin.load()
    plugin.start()

    plugin.stop()

    assert plugin.started is False
    assert plugin.is_started is False
    assert plugin.is_loaded is True


def test_name_property() -> None:
    """
    Deve retornar o nome do plugin.
    """

    plugin = MidasPlugin()

    assert (
        plugin.name
        == "Midas Official Driver"
    )


def test_version_property() -> None:
    """
    Deve retornar a versão do plugin.
    """

    plugin = MidasPlugin()

    assert plugin.version == "1.0.0"


def test_repr_contains_main_information() -> None:
    """
    O __repr__ deve conter as principais informações.
    """

    plugin = MidasPlugin()

    representation = repr(plugin)

    assert "MidasPlugin" in representation
    assert "Midas Official Driver" in representation
    assert "1.0.0" in representation
    assert "loaded=False" in representation
    assert "started=False" in representation