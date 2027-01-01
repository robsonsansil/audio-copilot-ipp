"""
Tests for DiscoveryFramework.
"""

from __future__ import annotations

from unittest.mock import MagicMock

from official_driver_framework.discovery.discovery_service import (
    DiscoveryService,
)
from official_driver_framework.discovery.plugin_discovery_loader import (
    PluginDiscoveryLoader,
)
from official_driver_framework.framework.discovery_framework import (
    DiscoveryFramework,
)
from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
)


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


def test_constructor_uses_default_service() -> None:
    """Should create a default DiscoveryService."""

    framework = DiscoveryFramework()

    assert isinstance(framework.service, DiscoveryService)


def test_constructor_uses_custom_service() -> None:
    """Should use the supplied DiscoveryService."""

    service = MagicMock(spec=DiscoveryService)

    framework = DiscoveryFramework(service=service)

    assert framework.service is service


def test_from_loader() -> None:
    """Should create a framework from a loader."""

    loader = MagicMock(spec=PluginDiscoveryLoader)

    framework = DiscoveryFramework.from_loader(loader)

    assert isinstance(framework, DiscoveryFramework)
    assert framework.service.loader is loader


def test_discover_delegates_to_service() -> None:
    """Should delegate discovery to the service."""

    service = MagicMock(spec=DiscoveryService)

    plugins = [create_plugin()]

    service.discover.return_value = plugins

    framework = DiscoveryFramework(service=service)

    result = framework.discover("dummy.package")

    service.discover.assert_called_once_with("dummy.package")
    assert result == plugins


def test_discover_returns_empty_list() -> None:
    """Should return an empty list."""

    service = MagicMock(spec=DiscoveryService)

    service.discover.return_value = []

    framework = DiscoveryFramework(service=service)

    result = framework.discover("dummy.package")

    service.discover.assert_called_once_with("dummy.package")
    assert result == []

