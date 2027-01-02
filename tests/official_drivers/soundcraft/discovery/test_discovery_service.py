"""
Tests

Soundcraft

Discovery Service.
"""

from src.official_drivers.soundcraft.discovery.broadcast import (
    Broadcast,
)
from src.official_drivers.soundcraft.discovery.device_filter import (
    DeviceFilter,
)
from src.official_drivers.soundcraft.discovery.discovery_service import (
    SoundcraftDiscoveryService,
)
from src.official_drivers.soundcraft.discovery.scanner import (
    Scanner,
)
from official_driver_framework.discovery.discovery_service import (
    DiscoveryService,
)


def test_discovery_service_instance() -> None:
    """
    Deve criar uma instância do serviço de descoberta.
    """
    service = SoundcraftDiscoveryService()

    assert isinstance(
        service,
        SoundcraftDiscoveryService,
    )


def test_discovery_service_inherits_framework() -> None:
    """
    Deve herdar do DiscoveryService do
    Official Driver Framework.
    """
    service = SoundcraftDiscoveryService()

    assert isinstance(
        service,
        DiscoveryService,
    )


def test_default_broadcast() -> None:
    """
    Deve criar um Broadcast padrão.
    """
    service = SoundcraftDiscoveryService()

    assert isinstance(
        service.broadcast,
        Broadcast,
    )


def test_default_device_filter() -> None:
    """
    Deve criar um DeviceFilter padrão.
    """
    service = SoundcraftDiscoveryService()

    assert isinstance(
        service.device_filter,
        DeviceFilter,
    )


def test_default_scanner() -> None:
    """
    Deve criar um Scanner padrão.
    """
    service = SoundcraftDiscoveryService()

    assert isinstance(
        service.scanner,
        Scanner,
    )


def test_custom_dependencies() -> None:
    """
    Deve utilizar as dependências
    fornecidas no construtor.
    """
    broadcast = Broadcast()
    device_filter = DeviceFilter()
    scanner = Scanner()

    service = SoundcraftDiscoveryService(
        broadcast=broadcast,
        device_filter=device_filter,
        scanner=scanner,
    )

    assert service.broadcast is broadcast
    assert service.device_filter is device_filter
    assert service.scanner is scanner


def test_repr_contains_class_name() -> None:
    """
    A representação textual deve conter
    o nome da classe.
    """
    service = SoundcraftDiscoveryService()

    assert (
        service.__class__.__name__
        in repr(service)
    )
