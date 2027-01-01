"""
Tests

Device Discovery Engine

Device status model.
"""

from src.discovery.enums.connection_state import ConnectionState
from src.discovery.enums.console_state import ConsoleState
from src.discovery.enums.discovery_state import DiscoveryState
from src.discovery.models.device_status import DeviceStatus


def test_default_values():
    status = DeviceStatus()

    assert status.console_state == ConsoleState.DISCOVERED
    assert status.discovery_state == DiscoveryState.IDLE
    assert status.connection_state == ConnectionState.DISCONNECTED


def test_is_connected_true():
    status = DeviceStatus(
        connection_state=ConnectionState.CONNECTED,
    )

    assert status.is_connected() is True


def test_is_connected_false():
    status = DeviceStatus()

    assert status.is_connected() is False


def test_is_discovered_true():
    status = DeviceStatus(
        console_state=ConsoleState.CONNECTED,
    )

    assert status.is_discovered() is True


def test_is_discovered_false():
    status = DeviceStatus(
        console_state=ConsoleState.LOST,
    )

    assert status.is_discovered() is False


def test_is_scanning_starting():
    status = DeviceStatus(
        discovery_state=DiscoveryState.STARTING,
    )

    assert status.is_scanning() is True


def test_is_scanning_scanning():
    status = DeviceStatus(
        discovery_state=DiscoveryState.SCANNING,
    )

    assert status.is_scanning() is True


def test_is_scanning_discovering():
    status = DeviceStatus(
        discovery_state=DiscoveryState.DISCOVERING,
    )

    assert status.is_scanning() is True


def test_is_scanning_false():
    status = DeviceStatus(
        discovery_state=DiscoveryState.COMPLETED,
    )

    assert status.is_scanning() is False


def test_repr():
    status = DeviceStatus(
        console_state=ConsoleState.CONNECTED,
        discovery_state=DiscoveryState.COMPLETED,
        connection_state=ConnectionState.CONNECTED,
    )

    assert repr(status) == (
        "DeviceStatus("
        "console_state='connected', "
        "discovery_state='completed', "
        "connection_state='connected')"
    )

