"""
Tests

Official Driver Plugin
Yamaha

Tests for session manager.
"""

from src.official_drivers.yamaha.connection import (
    YamahaConnection,
)
from src.official_drivers.yamaha.session import (
    YamahaSession,
)


def test_default_connection_instance() -> None:
    """
    Deve criar automaticamente uma conexÃ£o.
    """

    session = YamahaSession()

    assert isinstance(session.connection, YamahaConnection)


def test_initial_state() -> None:
    """
    Deve iniciar com a sessÃ£o inativa.
    """

    session = YamahaSession()

    assert session.is_active() is False


def test_open_session() -> None:
    """
    open() deve ativar a sessÃ£o.
    """

    session = YamahaSession()

    session.open()

    assert session.is_active() is True


def test_open_session_connects_automatically() -> None:
    """
    open() deve conectar automaticamente caso necessÃ¡rio.
    """

    session = YamahaSession()

    assert session.connection.is_connected() is False

    session.open()

    assert session.connection.is_connected() is True
    assert session.is_active() is True


def test_close_session() -> None:
    """
    close() deve encerrar a sessÃ£o.
    """

    session = YamahaSession()

    session.open()
    session.close()

    assert session.is_active() is False


def test_manufacturer() -> None:
    """
    Deve retornar o fabricante.
    """

    session = YamahaSession()

    assert session.manufacturer() == "Yamaha"


def test_plugin_name() -> None:
    """
    Deve retornar o nome do plugin.
    """

    session = YamahaSession()

    assert session.plugin_name() == "Yamaha Official Driver Plugin"


def test_version() -> None:
    """
    Deve retornar a versÃ£o do plugin.
    """

    session = YamahaSession()

    assert session.version() == "1.0.0"


def test_repr() -> None:
    """
    __repr__ deve conter informaÃ§Ãµes bÃ¡sicas.
    """

    session = YamahaSession()

    text = repr(session)

    assert "YamahaSession" in text
    assert "active=False" in text
    assert "Yamaha" in text
