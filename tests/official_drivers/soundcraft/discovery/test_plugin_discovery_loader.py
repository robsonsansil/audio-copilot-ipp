"""
Tests

Soundcraft

Plugin Discovery Loader.
"""

from src.official_drivers.soundcraft.discovery.plugin_discovery_loader import (
    SoundcraftPluginDiscoveryLoader,
)
from src.official_drivers.soundcraft.plugin import (
    SoundcraftPlugin,
)


def test_plugin_discovery_loader_instance() -> None:
    """
    Deve criar uma instância do Discovery Loader.
    """
    loader = SoundcraftPluginDiscoveryLoader()

    assert isinstance(
        loader,
        SoundcraftPluginDiscoveryLoader,
    )


def test_plugin_factory_is_configured() -> None:
    """
    Deve configurar corretamente a fábrica do plugin.
    """
    loader = SoundcraftPluginDiscoveryLoader()

    assert loader.plugin_factory is SoundcraftPlugin


def test_repr_contains_class_name() -> None:
    """
    A representação textual deve conter
    o nome da classe.
    """
    loader = SoundcraftPluginDiscoveryLoader()

    assert (
        loader.__class__.__name__
        in repr(loader)
    )
