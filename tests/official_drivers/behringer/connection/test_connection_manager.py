"""
Tests for Behringer connection manager.
"""

from src.official_drivers.behringer.connection.connection_manager import (
    BehringerConnectionManager,
)
from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


def test_default_values():
    """Valida os valores padrão."""

    manager = BehringerConnectionManager()

    assert manager.console is None
    assert manager.connected is False


def test_connect():
    """Deve conectar a uma console."""

    manager = BehringerConnectionManager()

    console = ConsoleInfo(
        model="X32",
        ip_address="192.168.1.100",
    )

    result = manager.connect(console)

    assert result is True
    assert manager.connected is True
    assert manager.console == console
    assert manager.is_connected() is True


def test_disconnect():
    """Deve desconectar da console."""

    manager = BehringerConnectionManager()

    console = ConsoleInfo(
        model="X32 Rack",
    )

    manager.connect(console)
    manager.disconnect()

    assert manager.console is None
    assert manager.connected is False
    assert manager.is_connected() is False


def test_reconnect_success():
    """Deve reconectar utilizando a última console conhecida."""

    manager = BehringerConnectionManager()

    console = ConsoleInfo(
        model="X32 Compact",
    )

    manager.connect(console)
    manager.connected = False

    result = manager.reconnect()

    assert result is True
    assert manager.connected is True
    assert manager.console == console


def test_reconnect_without_console():
    """Não deve reconectar sem uma console conhecida."""

    manager = BehringerConnectionManager()

    result = manager.reconnect()

    assert result is False
    assert manager.connected is False
    assert manager.console is None


def test_is_connected():
    """Valida o método is_connected()."""

    manager = BehringerConnectionManager()

    assert manager.is_connected() is False

    manager.connected = True

    assert manager.is_connected() is True
