"""
Audio Copilot

Official Driver Plugin
Soundcraft

Tests for Plugin Discovery Loader.
"""

from official_driver_framework.discovery.plugin_discovery_loader import (
    PluginDiscoveryLoader,
)

from src.official_drivers.soundcraft.plugin import (
    SoundcraftPlugin,
)
from src.official_drivers.soundcraft.plugin_discovery_loader import (
    SoundcraftPluginDiscoveryLoader,
)


def test_default_values() -> None:
    """
    Deve criar o discovery loader corretamente.
    """

    loader = SoundcraftPluginDiscoveryLoader()

    assert isinstance(
        loader,
        PluginDiscoveryLoader,
    )


def test_discover_plugin() -> None:
    """
    Deve descobrir uma instância do plugin.
    """

    loader = SoundcraftPluginDiscoveryLoader()

    plugin = loader.discover()

    assert isinstance(plugin, SoundcraftPlugin)


def test_discover_plugin_is_not_loaded() -> None:
    """
    O plugin descoberto não deve estar carregado.
    """

    loader = SoundcraftPluginDiscoveryLoader()

    plugin = loader.discover()

    assert plugin.loaded is False


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """

    loader = SoundcraftPluginDiscoveryLoader()

    representation = repr(loader)

    assert (
        "SoundcraftPluginDiscoveryLoader"
        in representation
    )

