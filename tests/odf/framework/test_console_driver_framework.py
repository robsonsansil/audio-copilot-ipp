"""
Tests for ConsoleDriverFramework.
"""

from __future__ import annotations

from unittest.mock import MagicMock

from official_driver_framework.framework.console_driver_framework import (
    ConsoleDriverFramework,
)
from official_driver_framework.framework.discovery_framework import (
    DiscoveryFramework,
)
from official_driver_framework.manager.plugin_manager import PluginManager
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
        author="Audio Copilot",
        license="MIT",
        supported_families=("Dummy",),
        supported_models=("Dummy",),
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


def test_constructor() -> None:
    """Should create default framework."""

    framework = ConsoleDriverFramework()

    assert isinstance(framework.discovery, DiscoveryFramework)
    assert isinstance(framework.manager, PluginManager)


def test_discover_delegates() -> None:
    """Should delegate discovery."""

    framework = ConsoleDriverFramework()

    framework.discovery.discover = MagicMock(return_value=["plugin"])

    result = framework.discover("plugins")

    framework.discovery.discover.assert_called_once_with("plugins")
    assert result == ["plugin"]


def test_register_delegates() -> None:
    """Should delegate plugin registration."""

    framework = ConsoleDriverFramework()

    framework.manager.add = MagicMock()

    plugin = create_plugin()

    framework.register(plugin)

    framework.manager.add.assert_called_once_with(plugin)


def test_unregister_delegates() -> None:
    """Should delegate plugin removal."""

    framework = ConsoleDriverFramework()

    framework.manager.remove = MagicMock(return_value=None)

    framework.unregister("dummy")

    framework.manager.remove.assert_called_once_with("dummy")


def test_load_all_delegates() -> None:
    """Should delegate load_all."""

    framework = ConsoleDriverFramework()

    framework.manager.load_all = MagicMock()

    framework.load_all()

    framework.manager.load_all.assert_called_once_with()


def test_start_all_delegates() -> None:
    """Should delegate start_all."""

    framework = ConsoleDriverFramework()

    framework.manager.start_all = MagicMock()

    framework.start_all()

    framework.manager.start_all.assert_called_once_with()


def test_stop_all_delegates() -> None:
    """Should delegate stop_all."""

    framework = ConsoleDriverFramework()

    framework.manager.stop_all = MagicMock()

    framework.stop_all()

    framework.manager.stop_all.assert_called_once_with()


def test_unload_all_delegates() -> None:
    """Should delegate unload_all."""

    framework = ConsoleDriverFramework()

    framework.manager.unload_all = MagicMock()

    framework.unload_all()

    framework.manager.unload_all.assert_called_once_with()

