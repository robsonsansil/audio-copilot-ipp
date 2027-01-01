"""
Tests for YamahaTransport.
"""

from src.official_drivers.yamaha.connection import (
    YamahaConnection,
)
from src.official_drivers.yamaha.transport import (
    YamahaTransport,
)


def test_default_values():
    transport = YamahaTransport()

    assert isinstance(transport.connection, YamahaConnection)
    assert transport.is_running() is False


def test_start():
    transport = YamahaTransport()

    transport.start()

    assert transport.is_running() is True
    assert transport.connection.is_connected() is True


def test_stop():
    transport = YamahaTransport()

    transport.start()
    transport.stop()

    assert transport.is_running() is False


def test_manufacturer():
    transport = YamahaTransport()

    assert transport.manufacturer() == "Yamaha"


def test_plugin_name():
    transport = YamahaTransport()

    assert transport.plugin_name() == "Yamaha Official Driver Plugin"


def test_version():
    transport = YamahaTransport()

    assert transport.version() == "1.0.0"


def test_repr():
    transport = YamahaTransport()

    expected = (
        "YamahaTransport("
        "running=False, "
        "manufacturer='Yamaha')"
    )

    assert repr(transport) == expected

