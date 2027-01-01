"""
Tests

Device Discovery Engine

Device identity model.
"""

from src.discovery.enums.protocol_type import ProtocolType
from src.discovery.models.device_identity import DeviceIdentity


def test_default_values():
    identity = DeviceIdentity()

    assert identity.manufacturer == ""
    assert identity.family == ""
    assert identity.model == ""
    assert identity.firmware == ""
    assert identity.serial_number == ""
    assert identity.protocol == ProtocolType.MANUAL


def test_full_name_complete():
    identity = DeviceIdentity(
        manufacturer="Soundcraft",
        family="Ui",
        model="Ui24R",
    )

    assert identity.full_name() == "Soundcraft Ui Ui24R"


def test_full_name_partial():
    identity = DeviceIdentity(
        manufacturer="Midas",
        model="MR18",
    )

    assert identity.full_name() == "Midas MR18"


def test_full_name_empty():
    identity = DeviceIdentity()

    assert identity.full_name() == ""


def test_has_serial_number_true():
    identity = DeviceIdentity(serial_number="ABC123456")

    assert identity.has_serial_number() is True


def test_has_serial_number_false():
    identity = DeviceIdentity()

    assert identity.has_serial_number() is False


def test_custom_protocol():
    identity = DeviceIdentity(
        protocol=ProtocolType.UDP_BROADCAST,
    )

    assert identity.protocol == ProtocolType.UDP_BROADCAST


def test_repr():
    identity = DeviceIdentity(
        manufacturer="Behringer",
        family="X32",
        model="X32 Rack",
        firmware="4.10",
        serial_number="SN123456",
        protocol=ProtocolType.PROPRIETARY,
    )

    assert repr(identity) == (
        "DeviceIdentity("
        "manufacturer='Behringer', "
        "family='X32', "
        "model='X32 Rack', "
        "firmware='4.10', "
        "serial_number='SN123456', "
        "protocol='proprietary')"
    )

