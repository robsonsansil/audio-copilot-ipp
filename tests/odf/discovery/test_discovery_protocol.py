"""
Tests for DiscoveryProtocol.
"""

from __future__ import annotations

from typing import Protocol

from official_driver_framework.discovery.discovery_protocol import (
    DiscoveryProtocol,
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


class DummyDiscovery:
    """Dummy implementation of DiscoveryProtocol."""

    def discover(
        self,
        package: str,
    ) -> list[OfficialDriverPlugin]:
        return [create_plugin()]


def test_is_protocol() -> None:
    """Should define a typing.Protocol."""

    assert issubclass(DiscoveryProtocol, Protocol)


def test_dummy_implements_protocol() -> None:
    """A compatible implementation should satisfy the protocol."""

    discovery: DiscoveryProtocol = DummyDiscovery()

    plugins = discovery.discover("dummy.package")

    assert len(plugins) == 1
    assert isinstance(plugins[0], OfficialDriverPlugin)

