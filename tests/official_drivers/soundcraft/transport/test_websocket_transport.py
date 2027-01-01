"""
Tests for WebSocket Transport.
"""

from src.official_drivers.soundcraft.transport.session import Session
from src.official_drivers.soundcraft.transport.websocket_transport import (
    WebSocketTransport,
)


def test_default_constructor():
    transport = WebSocketTransport()

    assert transport.port == 0
    assert transport.connected is False
    assert isinstance(transport.session, Session)


def test_custom_port():
    transport = WebSocketTransport(port=8080)

    assert transport.port == 8080


def test_connect():
    transport = WebSocketTransport()

    transport.connect()

    assert transport.connected is True
    assert transport.session.active is True


def test_disconnect():
    transport = WebSocketTransport()

    transport.connect()
    transport.disconnect()

    assert transport.connected is False
    assert transport.session.active is False


def test_send_when_disconnected():
    transport = WebSocketTransport()

    assert transport.send(b"hello") is False


def test_send_when_connected():
    transport = WebSocketTransport()

    transport.connect()

    assert transport.send(b"hello") is True


def test_receive_when_disconnected():
    transport = WebSocketTransport()

    assert transport.receive() == b""


def test_receive_when_connected():
    transport = WebSocketTransport()

    transport.connect()

    assert transport.receive() == b""


def test_reset():
    transport = WebSocketTransport()

    old_session_id = transport.session.session_id

    transport.connect()
    transport.reset()

    assert transport.connected is False
    assert transport.session.active is False
    assert transport.session.session_id != old_session_id


def test_repr():
    transport = WebSocketTransport()

    representation = repr(transport)

    assert representation == (
        "WebSocketTransport("
        "port=0, "
        "connected=False)"
    )
