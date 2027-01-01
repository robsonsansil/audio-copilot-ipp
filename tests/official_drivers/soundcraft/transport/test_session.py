"""
Audio Copilot

Official Driver Plugin
Soundcraft

Tests for Session.
"""

from src.official_drivers.soundcraft.transport.session import Session


def test_create_session():
    session = Session()

    assert isinstance(session, Session)


def test_session_id_is_string():
    session = Session()

    assert isinstance(session.session_id, str)
    assert len(session.session_id) > 0


def test_session_starts_inactive():
    session = Session()

    assert session.active is False


def test_start_session():
    session = Session()

    session.start()

    assert session.active is True


def test_stop_session():
    session = Session()

    session.start()
    session.stop()

    assert session.active is False


def test_reset_creates_new_session_id():
    session = Session()

    original_id = session.session_id

    session.start()
    session.reset()

    assert session.active is False
    assert session.session_id != original_id


def test_reset_multiple_times():
    session = Session()

    ids = {session.session_id}

    for _ in range(5):
        session.reset()
        ids.add(session.session_id)

    assert len(ids) == 6


def test_repr_when_inactive():
    session = Session()

    text = repr(session)

    assert "Session" in text
    assert "session_id='" in text
    assert "active=False" in text


def test_repr_when_active():
    session = Session()

    session.start()

    text = repr(session)

    assert "Session" in text
    assert "active=True" in text
