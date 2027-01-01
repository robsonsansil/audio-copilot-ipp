"""
Tests

Device Discovery Engine

Connection information model.
"""

from src.discovery.enums.connection_state import ConnectionState
from src.discovery.enums.protocol_type import ProtocolType
from src.discovery.models.connection_info import ConnectionInfo


def test_default_values():
    connection = ConnectionInfo()

    assert connection.ip_address == ""
    assert connection.port == 0
    assert connection.protocol == ProtocolType.MANUAL
    assert connection.state == ConnectionState.DISCONNECTED


def test_endpoint():
    connection = ConnectionInfo(
        ip_address="192.168.0.100",
        port=8888,
    )

    assert connection.endpoint() == "192.168.0.100:8888"


def test_is_connected_true():
    connection = ConnectionInfo(
        state=ConnectionState.CONNECTED,
    )

    assert connection.is_connected() is True


def test_is_connected_false():
    connection = ConnectionInfo(
        state=ConnectionState.DISCONNECTED,
    )

    assert connection.is_connected() is False


def test_custom_protocol():
    connection = ConnectionInfo(
        protocol=ProtocolType.UDP_BROADCAST,
    )

    assert connection.protocol == ProtocolType.UDP_BROADCAST


def test_custom_state():
    connection = ConnectionInfo(
        state=ConnectionState.RECONNECTING,
    )

    assert connection.state == ConnectionState.RECONNECTING


def test_repr():
    connection = ConnectionInfo(
        ip_address="10.0.0.5",
        port=10024,
        protocol=ProtocolType.PROPRIETARY,
        state=ConnectionState.CONNECTED,
    )

    assert repr(connection) == (
        "ConnectionInfo("
        "ip_address='10.0.0.5', "
        "port=10024, "
        "protocol='proprietary', "
        "state='connected')"
    )

