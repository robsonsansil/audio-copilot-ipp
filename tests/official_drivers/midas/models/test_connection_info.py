"""
Tests for ConnectionInfo.
"""

from src.official_drivers.midas.models.connection_info import (
    ConnectionInfo,
)


def create_connection() -> ConnectionInfo:
    """
    Cria uma conexão utilizada pelos testes.
    """

    return ConnectionInfo(
        host="192.168.0.10",
        port=10023,
        protocol="TCP",
        connected=False,
        authenticated=False,
        secure=False,
        session_id="",
        timeout=5.0,
        keep_alive=True,
    )


def test_default_values() -> None:
    """
    Deve criar a conexão com os valores esperados.
    """

    connection = create_connection()

    assert connection.host == "192.168.0.10"
    assert connection.port == 10023
    assert connection.protocol == "TCP"
    assert connection.connected is False
    assert connection.authenticated is False
    assert connection.secure is False
    assert connection.session_id == ""
    assert connection.timeout == 5.0
    assert connection.keep_alive is True


def test_endpoint() -> None:
    """
    Deve retornar o endpoint da conexão.
    """

    connection = create_connection()

    assert connection.endpoint() == "192.168.0.10:10023"


def test_is_connected_false() -> None:
    """
    Deve indicar que a conexão está desconectada.
    """

    connection = create_connection()

    assert connection.is_connected() is False


def test_is_connected_true() -> None:
    """
    Deve indicar que a conexão está conectada.
    """

    connection = create_connection()
    connection.connected = True

    assert connection.is_connected() is True


def test_is_authenticated_false() -> None:
    """
    Deve indicar que a conexão não está autenticada.
    """

    connection = create_connection()

    assert connection.is_authenticated() is False


def test_is_authenticated_true() -> None:
    """
    Deve indicar que a conexão está autenticada.
    """

    connection = create_connection()
    connection.authenticated = True

    assert connection.is_authenticated() is True


def test_repr() -> None:
    """
    Deve retornar a representação textual.
    """

    connection = create_connection()

    assert repr(connection) == (
        "ConnectionInfo("
        "endpoint='192.168.0.10:10023', "
        "protocol='TCP', "
        "connected=False)"
    )
