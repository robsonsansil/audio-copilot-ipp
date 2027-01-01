"""
Tests

Official Driver Plugin
Yamaha

Tests for connection manager.
"""

from src.official_drivers.yamaha.connection import (
    YamahaConnection,
)
from src.official_drivers.yamaha.plugin_contract import (
    YamahaPlugin,
)


def test_default_plugin_instance() -> None:
    """
    Deve criar automaticamente uma instância do plugin.
    """

    connection = YamahaConnection()

    assert isinstance(connection.plugin, YamahaPlugin)


def test_initial_connection_state() -> None:
    """
    Deve iniciar desconectado.
    """

    connection = YamahaConnection()

    assert connection.is_connected() is False


def test_connect_changes_state() -> None:
    """
    connect() deve alterar o estado para conectado.
    """

    connection = YamahaConnection()

    connection.connect()

    assert connection.is_connected() is True


def test_disconnect_changes_state() -> None:
    """
    disconnect() deve alterar o estado para desconectado.
    """

    connection = YamahaConnection()

    connection.connect()
    connection.disconnect()

    assert connection.is_connected() is False


def test_manufacturer() -> None:
    """
    Deve retornar o fabricante.
    """

    connection = YamahaConnection()

    assert connection.manufacturer() == "Yamaha"


def test_plugin_name() -> None:
    """
    Deve retornar o nome do plugin.
    """

    connection = YamahaConnection()

    assert connection.plugin_name() == "Yamaha Official Driver Plugin"


def test_version() -> None:
    """
    Deve retornar a versão do plugin.
    """

    connection = YamahaConnection()

    assert connection.version() == "1.0.0"


def test_repr() -> None:
    """
    __repr__ deve conter informações básicas.
    """

    connection = YamahaConnection()

    text = repr(connection)

    assert "YamahaConnection" in text
    assert "connected=False" in text
    assert "Yamaha" in text

