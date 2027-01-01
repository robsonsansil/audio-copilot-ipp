"""
Tests for Behringer discovery device filter.
"""

from src.official_drivers.behringer.discovery.device_filter import (
    BehringerDeviceFilter,
)
from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


def test_default_values():
    """Valida os valores padrão."""

    device_filter = BehringerDeviceFilter()

    assert device_filter.manufacturer == "Behringer"
    assert device_filter.family is None
    assert device_filter.online_only is False


def test_match_valid_console():
    """Deve aceitar uma console compatível."""

    device_filter = BehringerDeviceFilter()

    console = ConsoleInfo(
        model="X32",
        online=True,
    )

    assert device_filter.match(console) is True


def test_reject_wrong_manufacturer():
    """Deve rejeitar fabricante diferente."""

    device_filter = BehringerDeviceFilter()

    console = ConsoleInfo(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
    )

    assert device_filter.match(console) is False


def test_match_family():
    """Deve aceitar quando a família coincide."""

    device_filter = BehringerDeviceFilter(
        family="X32",
    )

    console = ConsoleInfo(
        family="X32",
        model="X32 Compact",
    )

    assert device_filter.match(console) is True


def test_reject_wrong_family():
    """Deve rejeitar família diferente."""

    device_filter = BehringerDeviceFilter(
        family="Wing",
    )

    console = ConsoleInfo(
        family="X32",
        model="X32",
    )

    assert device_filter.match(console) is False


def test_online_only_accept():
    """Deve aceitar console online."""

    device_filter = BehringerDeviceFilter(
        online_only=True,
    )

    console = ConsoleInfo(
        model="X32 Rack",
        online=True,
    )

    assert device_filter.match(console) is True


def test_online_only_reject():
    """Deve rejeitar console offline."""

    device_filter = BehringerDeviceFilter(
        online_only=True,
    )

    console = ConsoleInfo(
        model="X32 Rack",
        online=False,
    )

    assert device_filter.match(console) is False


def test_filter_returns_only_matching():
    """Deve retornar apenas consoles compatíveis."""

    device_filter = BehringerDeviceFilter(
        family="X32",
        online_only=True,
    )

    console1 = ConsoleInfo(
        model="X32",
        family="X32",
        online=True,
    )

    console2 = ConsoleInfo(
        model="X32 Compact",
        family="X32",
        online=False,
    )

    console3 = ConsoleInfo(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
        online=True,
    )

    result = device_filter.filter(
        [
            console1,
            console2,
            console3,
        ]
    )

    assert result == [console1]


def test_filter_empty_list():
    """Filtrar lista vazia deve retornar lista vazia."""

    device_filter = BehringerDeviceFilter()

    assert device_filter.filter([]) == []
