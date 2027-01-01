"""
Tests for DiscoveryService.
"""

from __future__ import annotations

from unittest.mock import MagicMock

from official_driver_framework.discovery.discovery_service import (
    DiscoveryService,
)
from official_driver_framework.discovery.plugin_discovery_loader import (
    PluginDiscoveryLoader,
)
from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.official_driver_plugin import OfficialDriverPlugin


class DummyPlugin(OfficialDriverPlugin):
    """Dummy plugin used for tests."""

    def _do_load(self) -> None:
        pass

    def _do_unload(self) -> None:
        pass


def create_metadata() -> OfficialDriverMetadata:
    """Creates metadata for tests."""

    return OfficialDriverMetadata(
        plugin_id="dummy",
        plugin_name="Dummy Plugin",
        manufacturer="Audio Copilot",
        version="1.0.0",
        framework_version="1.0.0",
        contract_version=1,
        description="Dummy plugin",
        website="https://example.com",
        author="OpenAI",
        license="MIT",
        supported_families=("Dummy",),
        supported_models=("Dummy Model",),
        supported_protocols=("TCP",),
        default_port=1234,
        default_timeout=5.0,
        default_protocol="TCP",
        enabled=True,
        official=True,
    )


def create_plugin() -> DummyPlugin:
    """Creates a dummy plugin."""

    return DummyPlugin(metadata=create_metadata())


def test_constructor_uses_default_loader() -> None:
    """Should create a default PluginDiscoveryLoader."""

    service = DiscoveryService()

    assert isinstance(service.loader, PluginDiscoveryLoader)


def test_constructor_uses_custom_loader() -> None:
    """Should use the supplied loader."""

    loader = MagicMock(spec=PluginDiscoveryLoader)

    service = DiscoveryService(loader)

    assert service.loader is loader


def test_discover_delegates_to_loader() -> None:
    """Should delegate discovery to the loader."""

    loader = MagicMock(spec=PluginDiscoveryLoader)
    plugins = [create_plugin()]

    loader.discover.return_value = plugins

    service = DiscoveryService(loader)

    result = service.discover("dummy.package")

    loader.discover.assert_called_once_with("dummy.package")
    assert result == plugins


def test_discover_returns_empty_list() -> None:
    """Should return an empty list when no plugins are found."""

    loader = MagicMock(spec=PluginDiscoveryLoader)

    loader.discover.return_value = []

    service = DiscoveryService(loader)

    result = service.discover("dummy.package")

    assert result == []

