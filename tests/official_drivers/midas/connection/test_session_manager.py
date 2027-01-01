"""
Audio Copilot

Official Driver Plugin
Midas

Tests for session manager.
"""

from src.official_drivers.midas.connection.session_manager import (
    MidasSessionManager,
)
from src.official_drivers.midas.models.connection_info import (
    ConnectionInfo,
)


def create_connection() -> ConnectionInfo:
    """
    Cria uma conexão de teste.
    """

    return ConnectionInfo(
        host="192.168.0.10",
        port=10023,
    )


def test_open_session() -> None:
    """
    Deve abrir uma nova sessão.
    """

    manager = MidasSessionManager(
        connection=create_connection(),
    )

    manager.open_session("SESSION-001")

    assert manager.has_session is True
    assert manager.session_id == "SESSION-001"
    assert manager.connection.authenticated is True


def test_close_session() -> None:
    """
    Deve encerrar a sessão.
    """

    manager = MidasSessionManager(
        connection=create_connection(),
    )

    manager.open_session("SESSION-001")
    manager.close_session()

    assert manager.has_session is False
    assert manager.session_id == ""
    assert manager.connection.authenticated is False


def test_reset_session() -> None:
    """
    Deve reiniciar a sessão.
    """

    manager = MidasSessionManager(
        connection=create_connection(),
    )

    manager.open_session("SESSION-001")
    manager.reset_session()

    assert manager.has_session is False
    assert manager.session_id == ""
    assert manager.connection.authenticated is False


def test_session_id_property() -> None:
    """
    Deve retornar o identificador da sessão.
    """

    manager = MidasSessionManager(
        connection=create_connection(),
    )

    manager.open_session("ABC123")

    assert manager.session_id == "ABC123"


def test_has_session_without_session() -> None:
    """
    Não deve existir sessão ao iniciar.
    """

    manager = MidasSessionManager(
        connection=create_connection(),
    )

    assert manager.has_session is False


def test_repr() -> None:
    """
    Deve gerar representação textual.
    """

    manager = MidasSessionManager(
        connection=create_connection(),
    )

    manager.open_session("SESSION-001")

    text = repr(manager)

    assert "MidasSessionManager" in text
    assert "SESSION-001" in text
    assert "authenticated=True" in text
