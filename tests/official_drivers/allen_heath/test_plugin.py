"""
Tests for Allen & Heath Official Driver Plugin.
"""

from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
)

from src.official_drivers.allen_heath.metadata import (
    ALLEN_HEATH_METADATA,
)
from src.official_drivers.allen_heath.plugin import (
    AllenHeathPlugin,
)


def test_plugin_instance() -> None:
    """
    Deve instanciar corretamente o plugin.
    """

    plugin = AllenHeathPlugin()

    assert isinstance(plugin, AllenHeathPlugin)
    assert isinstance(plugin, OfficialDriverPlugin)


def test_metadata() -> None:
    """
    Deve utilizar os metadados oficiais.
    """

    plugin = AllenHeathPlugin()

    assert plugin.metadata is ALLEN_HEATH_METADATA


def test_plugin_information() -> None:
    """
    Deve expor corretamente as informações do plugin.
    """

    plugin = AllenHeathPlugin()

    assert plugin.plugin_id == "allen_heath"
    assert (
        plugin.plugin_name
        == "Allen & Heath Official Driver Plugin"
    )
    assert plugin.manufacturer == "Allen & Heath"


def test_supported_families() -> None:
    """
    Deve informar as famílias suportadas.
    """

    plugin = AllenHeathPlugin()

    assert plugin.supported_families == (
        "SQ Series",
        "Qu Series",
        "Avantis Series",
        "dLive Series",
        "CQ Series",
    )


def test_supported_models() -> None:
    """
    Deve informar os modelos suportados.
    """

    plugin = AllenHeathPlugin()

    expected = (
        "SQ5",
        "SQ6",
        "SQ7",
        "Qu16",
        "Qu24",
        "Qu32",
        "QuSB",
        "QuPac",
        "Avantis",
        "Avantis Solo",
        "dLive C1500",
        "dLive C2500",
        "dLive C3500",
        "dLive S3000",
        "dLive S5000",
        "dLive S7000",
        "CQ12T",
        "CQ18T",
        "CQ20B",
    )

    assert plugin.supported_models == expected


def test_load() -> None:
    """
    Deve carregar o plugin.
    """

    plugin = AllenHeathPlugin()

    assert not plugin.loaded

    plugin.load()

    assert plugin.loaded
    assert plugin.is_loaded


def test_unload() -> None:
    """
    Deve descarregar o plugin.
    """

    plugin = AllenHeathPlugin()

    plugin.load()
    plugin.start()
    plugin.unload()

    assert not plugin.loaded
    assert not plugin.started


def test_start() -> None:
    """
    Deve iniciar o plugin.
    """

    plugin = AllenHeathPlugin()

    plugin.load()
    plugin.start()

    assert plugin.started
    assert plugin.is_started


def test_stop() -> None:
    """
    Deve interromper o plugin.
    """

    plugin = AllenHeathPlugin()

    plugin.load()
    plugin.start()
    plugin.stop()

    assert not plugin.started
    assert not plugin.is_started


def test_initialize() -> None:
    """
    initialize() deve carregar o plugin.
    """

    plugin = AllenHeathPlugin()

    plugin.initialize()

    assert plugin.loaded


def test_shutdown() -> None:
    """
    shutdown() deve parar e descarregar o plugin.
    """

    plugin = AllenHeathPlugin()

    plugin.load()
    plugin.start()
    plugin.shutdown()

    assert not plugin.loaded
    assert not plugin.started


def test_repr() -> None:
    """
    Deve conter as principais informações.
    """

    plugin = AllenHeathPlugin()

    representation = repr(plugin)

    assert "AllenHeathPlugin" in representation
    assert "allen_heath" in representation
    assert "Allen & Heath Official Driver Plugin" in representation

