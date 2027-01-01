"""
Tests for the Midas discovery service.
"""

from src.official_drivers.midas.discovery.discovery_service import (
    MidasDiscoveryService,
)
from src.official_drivers.midas.models.console_info import (
    ConsoleInfo,
)


def create_console() -> ConsoleInfo:
    """
    Cria uma console para testes.
    """

    return ConsoleInfo(
        manufacturer="Midas",
        family="M32",
        model="M32",
        ip_address="192.168.1.100",
        firmware="1.0.0",
        online=True,
    )


def test_initial_state() -> None:
    """
    Deve iniciar sem consoles e sem varredura.
    """

    service = MidasDiscoveryService()

    assert service.discovered_count == 0
    assert service.is_scanning is False
    assert service.consoles == []


def test_start_scan() -> None:
    """
    Deve iniciar a descoberta.
    """

    service = MidasDiscoveryService()

    service.start()

    assert service.is_scanning is True


def test_stop_scan() -> None:
    """
    Deve interromper a descoberta.
    """

    service = MidasDiscoveryService()

    service.start()
    service.stop()

    assert service.is_scanning is False


def test_add_console() -> None:
    """
    Deve adicionar uma console descoberta.
    """

    service = MidasDiscoveryService()
    console = create_console()

    service.add_console(console)

    assert service.discovered_count == 1
    assert console in service.consoles


def test_remove_console() -> None:
    """
    Deve remover uma console descoberta.
    """

    service = MidasDiscoveryService()
    console = create_console()

    service.add_console(console)
    service.remove_console(console)

    assert service.discovered_count == 0
    assert console not in service.consoles


def test_remove_unknown_console() -> None:
    """
    Remover uma console inexistente não deve gerar erro.
    """

    service = MidasDiscoveryService()

    service.remove_console(create_console())

    assert service.discovered_count == 0


def test_clear() -> None:
    """
    Deve limpar todas as consoles descobertas.
    """

    service = MidasDiscoveryService()

    service.add_console(create_console())
    service.add_console(
        ConsoleInfo(
            manufacturer="Midas",
            family="M32",
            model="M32R",
            ip_address="192.168.1.101",
            firmware="1.0.0",
            online=True,
        )
    )

    assert service.discovered_count == 2

    service.clear()

    assert service.discovered_count == 0
    assert service.consoles == []


def test_repr() -> None:
    """
    Deve gerar representação textual.
    """

    service = MidasDiscoveryService()

    text = repr(service)

    assert "MidasDiscoveryService" in text
    assert "scanning=False" in text
    assert "consoles=0" in text
