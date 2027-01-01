"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Tests for Discovery Service.
"""

from src.official_drivers.allen_heath.discovery.discovery_service import (
    AllenHeathDiscoveryService,
)
from src.official_drivers.allen_heath.metadata import (
    ALLEN_HEATH_METADATA,
)


def test_default_values() -> None:
    """
    Deve criar o serviço corretamente.
    """

    service = AllenHeathDiscoveryService()

    assert service.metadata is ALLEN_HEATH_METADATA
    assert service.running is False


def test_manufacturer() -> None:
    """
    Deve retornar o fabricante corretamente.
    """

    service = AllenHeathDiscoveryService()

    assert service.manufacturer == "Allen & Heath"


def test_plugin_name() -> None:
    """
    Deve retornar o nome do plugin.
    """

    service = AllenHeathDiscoveryService()

    assert (
        service.plugin_name
        == "Allen & Heath Official Driver Plugin"
    )


def test_plugin_version() -> None:
    """
    Deve retornar a versão do plugin.
    """

    service = AllenHeathDiscoveryService()

    assert service.plugin_version == "1.0.0"


def test_start() -> None:
    """
    Deve iniciar o serviço.
    """

    service = AllenHeathDiscoveryService()

    assert service.running is False

    service.start()

    assert service.running is True
    assert service.is_running()


def test_stop() -> None:
    """
    Deve interromper o serviço.
    """

    service = AllenHeathDiscoveryService()

    service.start()
    service.stop()

    assert service.running is False
    assert not service.is_running()


def test_discover() -> None:
    """
    Deve retornar uma lista vazia.
    """

    service = AllenHeathDiscoveryService()

    consoles = service.discover()

    assert consoles == []
    assert isinstance(consoles, list)


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter as principais informações.
    """

    service = AllenHeathDiscoveryService()

    representation = repr(service)

    assert "AllenHeathDiscoveryService" in representation
    assert "Allen & Heath Official Driver Plugin" in representation
    assert "running=False" in representation

