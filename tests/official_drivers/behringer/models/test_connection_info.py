"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Connection information model.
"""

from src.official_drivers.behringer.models.connection_info import (
    ConnectionInfo,
)


def test_default_values() -> None:
    """
    Deve iniciar com os valores padrão.
    """

    connection = ConnectionInfo()

    assert connection.host == ""
    assert connection.port == 10023
    assert connection.protocol == "TCP"
    assert connection.connected is False
    assert connection.authenticated is False
    assert connection.secure is False
    assert connection.session_id == ""
    assert connection.timeout == 5.0
    assert connection.keep_alive is True


def test_custom_values() -> None:
    """
    Deve armazenar corretamente os valores informados.
    """

    connection = ConnectionInfo(
        host="192.168.0.100",
        port=10024,
        protocol="UDP",
        connected=True,
        authenticated=True,
        secure=True,
        session_id="session-001",
        timeout=10.0,
        keep_alive=False,
    )

    assert connection.host == "192.168.0.100"
    assert connection.port == 10024
    assert connection.protocol == "UDP"
    assert connection.connected is True
    assert connection.authenticated is True
    assert connection.secure is True
    assert connection.session_id == "session-001"
    assert connection.timeout == 10.0
    assert connection.keep_alive is False


def test_endpoint() -> None:
    """
    Deve retornar o endpoint corretamente.
    """

    connection = ConnectionInfo(
        host="10.0.0.15",
        port=10023,
    )

    assert connection.endpoint() == "10.0.0.15:10023"


def test_is_connected_returns_true() -> None:
    """
    Deve retornar True quando conectado.
    """

    connection = ConnectionInfo(
        connected=True,
    )

    assert connection.is_connected() is True


def test_is_connected_returns_false() -> None:
    """
    Deve retornar False quando desconectado.
    """

    connection = ConnectionInfo(
        connected=False,
    )

    assert connection.is_connected() is False


def test_is_authenticated_returns_true() -> None:
    """
    Deve retornar True quando autenticado.
    """

    connection = ConnectionInfo(
        authenticated=True,
    )

    assert connection.is_authenticated() is True


def test_is_authenticated_returns_false() -> None:
    """
    Deve retornar False quando não autenticado.
    """

    connection = ConnectionInfo(
        authenticated=False,
    )

    assert connection.is_authenticated() is False


def test_repr_contains_main_information() -> None:
    """
    Deve gerar uma representação textual útil.
    """

    connection = ConnectionInfo(
        host="192.168.1.50",
        port=10023,
        protocol="TCP",
        connected=True,
    )

    representation = repr(connection)

    assert "ConnectionInfo" in representation
    assert "endpoint='192.168.1.50:10023'" in representation
    assert "protocol='TCP'" in representation
    assert "connected=True" in representation
