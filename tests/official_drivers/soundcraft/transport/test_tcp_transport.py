"""
Audio Copilot

Official Driver Plugin
Soundcraft

Tests for TCP Transport.
"""

from src.official_drivers.soundcraft.transport.session import Session
from src.official_drivers.soundcraft.transport.tcp_transport import (
    TCPTransport,
)


def test_create_tcp_transport():
    transport = TCPTransport()

    assert isinstance(transport, TCPTransport)


def test_default_port():
    transport = TCPTransport()

    assert transport.port == TCPTransport.DEFAULT_PORT


def test_custom_port():
    transport = TCPTransport(port=49152)

    assert transport.port == 49152


def test_session_property():
    transport = TCPTransport()

    assert isinstance(transport.session, Session)


def test_initial_state():
    transport = TCPTransport()

    assert transport.connected is False
    assert transport.session.active is False


def test_connect():
    transport = TCPTransport()

    transport.connect()

    assert transport.connected is True
    assert transport.session.active is True


def test_disconnect():
    transport = TCPTransport()

    transport.connect()
    transport.disconnect()

    assert transport.connected is False
    assert transport.session.active is False


def test_send_without_connection():
    transport = TCPTransport()

    assert transport.send(b"hello") is False


def test_send_with_connection():
    transport = TCPTransport()

    transport.connect()

    assert transport.send(b"hello") is True


def test_receive_without_connection():
    transport = TCPTransport()

    assert transport.receive() == b""


def test_receive_with_connection():
    transport = TCPTransport()

    transport.connect()

    assert transport.receive() == b""


def test_reset():
    transport = TCPTransport()

    original_session = transport.session.session_id

    transport.connect()

    transport.reset()

    assert transport.connected is False
    assert transport.session.active is False
    assert transport.session.session_id != original_session


def test_repr_disconnected():
    transport = TCPTransport()

    text = repr(transport)

    assert "TCPTransport" in text
    assert "connected=False" in text
    assert f"port={transport.port}" in text


def test_repr_connected():
    transport = TCPTransport(port=1234)

    transport.connect()

    text = repr(transport)

    assert "TCPTransport" in text
    assert "connected=True" in text
    assert "port=1234" in text
