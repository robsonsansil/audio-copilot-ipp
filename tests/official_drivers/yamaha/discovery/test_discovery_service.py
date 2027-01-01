"""
Tests for Yamaha Discovery Service.
"""

from src.official_drivers.yamaha.discovery.discovery_service import (
    YamahaDiscoveryService,
)
from src.official_drivers.yamaha.discovery.discovery_result import (
    DiscoveryResult,
)
from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
    PLUGIN_NAME,
    PLUGIN_VERSION,
)


def test_initial_state() -> None:
    """
    Deve iniciar parado.
    """

    service = YamahaDiscoveryService()

    assert service.is_running() is False


def test_start() -> None:
    """
    Deve iniciar o serviço.
    """

    service = YamahaDiscoveryService()

    service.start()

    assert service.is_running() is True


def test_stop() -> None:
    """
    Deve interromper o serviço.
    """

    service = YamahaDiscoveryService()

    service.start()
    service.stop()

    assert service.is_running() is False


def test_discover_returns_empty_list() -> None:
    """
    Nesta implementação inicial nenhuma console é encontrada.
    """

    service = YamahaDiscoveryService()

    result = service.discover()

    assert isinstance(result, list)
    assert result == []


def test_discover_result_type() -> None:
    """
    A lista retornada deve conter DiscoveryResult.
    """

    service = YamahaDiscoveryService()

    result = service.discover()

    assert all(isinstance(item, DiscoveryResult) for item in result)


def test_manufacturer() -> None:
    """
    Deve retornar o fabricante.
    """

    service = YamahaDiscoveryService()

    assert service.manufacturer() == MANUFACTURER


def test_plugin_name() -> None:
    """
    Deve retornar o nome do plugin.
    """

    service = YamahaDiscoveryService()

    assert service.plugin_name() == PLUGIN_NAME


def test_version() -> None:
    """
    Deve retornar a versão.
    """

    service = YamahaDiscoveryService()

    assert service.version() == PLUGIN_VERSION


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """

    service = YamahaDiscoveryService()

    representation = repr(service)

    assert "YamahaDiscoveryService" in representation
    assert MANUFACTURER in representation

