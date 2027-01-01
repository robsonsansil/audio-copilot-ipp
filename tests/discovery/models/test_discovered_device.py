"""
Tests

Device Discovery Engine

Discovered device model.
"""

from src.discovery.enums.connection_state import ConnectionState
from src.discovery.models.connection_info import ConnectionInfo
from src.discovery.models.device_identity import DeviceIdentity
from src.discovery.models.device_status import DeviceStatus
from src.discovery.models.discovered_device import DiscoveredDevice


def test_default_values():
    device = DiscoveredDevice()

    assert device.device_id
    assert isinstance(device.identity, DeviceIdentity)
    assert isinstance(device.connection, ConnectionInfo)
    assert isinstance(device.status, DeviceStatus)


def test_manufacturer():
    device = DiscoveredDevice(
        identity=DeviceIdentity(
            manufacturer="Soundcraft",
        ),
    )

    assert device.manufacturer() == "Soundcraft"


def test_family():
    device = DiscoveredDevice(
        identity=DeviceIdentity(
            family="Ui",
        ),
    )

    assert device.family() == "Ui"


def test_model():
    device = DiscoveredDevice(
        identity=DeviceIdentity(
            model="Ui24R",
        ),
    )

    assert device.model() == "Ui24R"


def test_full_name():
    device = DiscoveredDevice(
        identity=DeviceIdentity(
            manufacturer="Soundcraft",
            family="Ui",
            model="Ui24R",
        ),
    )

    assert device.full_name() == "Soundcraft Ui Ui24R"


def test_endpoint():
    device = DiscoveredDevice(
        connection=ConnectionInfo(
            ip_address="192.168.1.100",
            port=10024,
        ),
    )

    assert device.endpoint() == "192.168.1.100:10024"


def test_is_connected_true():
    device = DiscoveredDevice(
        status=DeviceStatus(
            connection_state=ConnectionState.CONNECTED,
        ),
    )

    assert device.is_connected() is True


def test_is_connected_false():
    device = DiscoveredDevice()

    assert device.is_connected() is False


def test_repr():
    device = DiscoveredDevice(
        device_id="device-001",
        identity=DeviceIdentity(
            manufacturer="Midas",
            family="MR Series",
            model="MR18",
        ),
        connection=ConnectionInfo(
            ip_address="10.0.0.10",
            port=10024,
        ),
        status=DeviceStatus(
            connection_state=ConnectionState.CONNECTED,
        ),
    )

    assert repr(device) == (
        "DiscoveredDevice("
        "device_id='device-001', "
        "manufacturer='Midas', "
        "family='MR Series', "
        "model='MR18', "
        "endpoint='10.0.0.10:10024', "
        "connection_state='connected')"
    )

