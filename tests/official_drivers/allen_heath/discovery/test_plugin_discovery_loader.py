"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Tests for Plugin Discovery Loader.
"""

from official_driver_framework.discovery.plugin_discovery_loader import (
    PluginDiscoveryLoader,
)

from src.official_drivers.allen_heath.discovery.plugin_discovery_loader import (
    AllenHeathPluginDiscoveryLoader,
)


def test_plugin_discovery_loader_instance() -> None:
    """
    Deve instanciar o Discovery Loader.
    """

    loader = AllenHeathPluginDiscoveryLoader()

    assert isinstance(
        loader,
        AllenHeathPluginDiscoveryLoader,
    )


def test_plugin_discovery_loader_inherits_framework_loader() -> None:
    """
    Deve herdar do PluginDiscoveryLoader do ODF.
    """

    loader = AllenHeathPluginDiscoveryLoader()

    assert isinstance(
        loader,
        PluginDiscoveryLoader,
    )


def test_plugin_discovery_loader_has_discover_method() -> None:
    """
    Deve disponibilizar o método discover().
    """

    loader = AllenHeathPluginDiscoveryLoader()

    assert callable(loader.discover)


def test_plugin_discovery_loader_has_load_plugin_method() -> None:
    """
    Deve disponibilizar o método load_plugin().
    """

    loader = AllenHeathPluginDiscoveryLoader()

    assert callable(loader.load_plugin)


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """

    loader = AllenHeathPluginDiscoveryLoader()

    assert (
        "AllenHeathPluginDiscoveryLoader"
        in repr(loader)
    )
