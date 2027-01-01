"""
Tests for Connection Manager.
"""

from src.official_drivers.soundcraft.connection.connection_manager import (
    ConnectionManager,
)
from src.official_drivers.soundcraft.connection.connection_state import (
    ConnectionState,
)


def test_create_connection_manager() -> None:
    """
    Deve criar um ConnectionManager.
    """
    manager = ConnectionManager()

    assert isinstance(manager, ConnectionManager)


def test_initial_state() -> None:
    """
    Deve iniciar desconectado.
    """
    manager = ConnectionManager()

    assert isinstance(manager.state, ConnectionState)
    assert manager.is_connected is False
    assert manager.address is None
    assert manager.port is None


def test_connect() -> None:
    """
    Deve estabelecer uma conexão lógica.
    """
    manager = ConnectionManager()

    manager.connect("192.168.0.100", 80)

    assert manager.is_connected is True
    assert manager.address == "192.168.0.100"
    assert manager.port == 80


def test_disconnect() -> None:
    """
    Deve encerrar uma conexão.
    """
    manager = ConnectionManager()

    manager.connect("192.168.0.100", 80)
    manager.disconnect()

    assert manager.is_connected is False
    assert manager.address is None
    assert manager.port is None


def test_reset() -> None:
    """
    reset() deve limpar completamente a conexão.
    """
    manager = ConnectionManager()

    manager.connect("192.168.0.100", 80)
    manager.reset()

    assert manager.is_connected is False
    assert manager.address is None
    assert manager.port is None


def test_multiple_connections() -> None:
    """
    Deve permitir alterar a conexão.
    """
    manager = ConnectionManager()

    manager.connect("192.168.0.10", 80)

    assert manager.address == "192.168.0.10"
    assert manager.port == 80

    manager.connect("192.168.0.20", 443)

    assert manager.address == "192.168.0.20"
    assert manager.port == 443
    assert manager.is_connected is True


def test_state_property() -> None:
    """
    Deve retornar o objeto ConnectionState.
    """
    manager = ConnectionManager()

    assert isinstance(manager.state, ConnectionState)


def test_repr() -> None:
    """
    __repr__ deve conter as principais informações.
    """
    manager = ConnectionManager()

    manager.connect("192.168.0.100", 80)

    representation = repr(manager)

    assert "ConnectionManager" in representation
    assert "connected=True" in representation
    assert "192.168.0.100" in representation
    assert "80" in representation
