"""
Audio Copilot

Official Driver Plugin
Midas

Tests for connection manager.
"""

from src.official_drivers.midas.connection.connection_manager import (
    MidasConnectionManager,
)
from src.official_drivers.midas.models.connection_info import (
    ConnectionInfo,
)


def create_connection() -> ConnectionInfo:
    """
    Cria uma conexão válida para os testes.
    """

    return ConnectionInfo(
        host="192.168.0.10",
        port=10023,
        protocol="TCP",
    )


def test_connect() -> None:
    """
    Deve estabelecer a conexão.
    """

    manager = MidasConnectionManager(
        connection=create_connection(),
    )

    manager.connect()

    assert manager.is_connected is True
    assert manager.connection.connected is True


def test_disconnect() -> None:
    """
    Deve encerrar a conexão.
    """

    manager = MidasConnectionManager(
        connection=create_connection(),
    )

    manager.connect()
    manager.authenticate()
    manager.disconnect()

    assert manager.is_connected is False
    assert manager.is_authenticated is False


def test_authenticate_when_connected() -> None:
    """
    Deve autenticar uma conexão ativa.
    """

    manager = MidasConnectionManager(
        connection=create_connection(),
    )

    manager.connect()
    manager.authenticate()

    assert manager.is_authenticated is True


def test_authenticate_without_connection() -> None:
    """
    Não deve autenticar quando não houver conexão.
    """

    manager = MidasConnectionManager(
        connection=create_connection(),
    )

    manager.authenticate()

    assert manager.is_authenticated is False


def test_unauthenticate() -> None:
    """
    Deve remover a autenticação.
    """

    manager = MidasConnectionManager(
        connection=create_connection(),
    )

    manager.connect()
    manager.authenticate()
    manager.unauthenticate()

    assert manager.is_authenticated is False


def test_repr() -> None:
    """
    Deve gerar a representação textual do gerenciador.
    """

    manager = MidasConnectionManager(
        connection=create_connection(),
    )

    representation = repr(manager)

    assert "MidasConnectionManager" in representation
    assert "192.168.0.10:10023" in representation
    assert "connected=False" in representation
    assert "authenticated=False" in representation
