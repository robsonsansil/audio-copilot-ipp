"""
Tests for Behringer ConsoleInfo model.
"""

import pytest

from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


def test_default_values():
    """Valida os valores padrão."""

    console = ConsoleInfo()

    assert console.manufacturer == "Behringer"
    assert console.family == "X32"
    assert console.model == ""
    assert console.ip_address == ""
    assert console.mac_address == ""
    assert console.serial_number == ""
    assert console.firmware == ""
    assert console.port == 10023
    assert console.online is False
    assert console.discovered is False
    assert console.nickname == ""


def test_custom_values():
    """Valida a criação com valores personalizados."""

    console = ConsoleInfo(
        model="X32 Rack",
        ip_address="192.168.0.100",
        mac_address="AA:BB:CC:DD:EE:FF",
        serial_number="SN123456",
        firmware="4.10",
        port=10024,
        online=True,
        discovered=True,
        nickname="FOH",
    )

    assert console.manufacturer == "Behringer"
    assert console.family == "X32"
    assert console.model == "X32 Rack"
    assert console.ip_address == "192.168.0.100"
    assert console.mac_address == "AA:BB:CC:DD:EE:FF"
    assert console.serial_number == "SN123456"
    assert console.firmware == "4.10"
    assert console.port == 10024
    assert console.online is True
    assert console.discovered is True
    assert console.nickname == "FOH"


def test_repr():
    """Valida a representação textual."""

    console = ConsoleInfo(
        model="X32 Compact",
        ip_address="10.0.0.20",
        online=True,
    )

    representation = repr(console)

    assert "ConsoleInfo" in representation
    assert "X32 Compact" in representation
    assert "10.0.0.20" in representation
    assert "online=True" in representation


def test_console_info_is_frozen():
    """Valida que a classe é imutável."""

    console = ConsoleInfo()

    with pytest.raises(Exception):
        console.model = "X32"
