"""
Tests for Behringer transport session.
"""

from datetime import datetime

from src.official_drivers.behringer.transport.session import (
    BehringerSession,
)


def test_default_values():
    """Valida os valores padrão."""

    session = BehringerSession()

    assert session.session_id == ""
    assert session.connected is False
    assert session.authenticated is False
    assert session.started_at is None
    assert session.last_activity is None
    assert session.active is False


def test_connect():
    """Valida a abertura da sessão."""

    session = BehringerSession()

    session.connect()

    assert session.connected is True
    assert session.active is True
    assert isinstance(session.started_at, datetime)
    assert isinstance(session.last_activity, datetime)


def test_disconnect():
    """Valida o encerramento da sessão."""

    session = BehringerSession()

    session.connect()
    session.authenticate()
    session.disconnect()

    assert session.connected is False
    assert session.authenticated is False
    assert session.active is False


def test_authenticate_when_connected():
    """Autenticação deve funcionar com sessão conectada."""

    session = BehringerSession()

    session.connect()
    session.authenticate()

    assert session.authenticated is True
    assert session.last_activity is not None


def test_authenticate_without_connection():
    """Não deve autenticar quando desconectado."""

    session = BehringerSession()

    session.authenticate()

    assert session.authenticated is False


def test_logout():
    """Valida o logout da sessão."""

    session = BehringerSession()

    session.connect()
    session.authenticate()

    assert session.authenticated is True

    session.logout()

    assert session.authenticated is False


def test_touch():
    """Valida atualização da última atividade."""

    session = BehringerSession()

    session.connect()

    previous = session.last_activity

    session.touch()

    assert session.last_activity is not None
    assert session.last_activity >= previous


def test_active_property():
    """Valida a propriedade active."""

    session = BehringerSession()

    assert session.active is False

    session.connect()

    assert session.active is True
