"""
Audio Copilot

Official Driver Plugin
Soundcraft

Tests for UDP Transport.
"""

from src.official_drivers.soundcraft.transport.session import Session
from src.official_drivers.soundcraft.transport.udp_transport import (
    UDPTransport,
)


def test_create_udp_transport():
    transport = UDPTransport()

    assert isinstance(transport, UDPTransport)


def test_default_port():
    transport = UDPTransport()

    assert transport.port == UDPTransport.DEFAULT_PORT


def test_custom_port():
    transport = UDPTransport(port=49152)

    assert transport.port == 49152


def test_session_property():
    transport = UDPTransport()

    assert isinstance(transport.session, Session)


def test_initial_state():
    transport = UDPTransport()

    assert transport.connected is False
    assert transport.session.active is False


def test_connect():
    transport = UDPTransport()

    transport.connect()

    assert transport.connected is True
    assert transport.session.active is True


def test_disconnect():
    transport = UDPTransport()

    transport.connect()
    transport.disconnect()

    assert transport.connected is False
    assert transport.session.active is False


def test_send_without_connection():
    transport = UDPTransport()

    assert transport.send(b"hello") is False


def test_send_with_connection():
    transport = UDPTransport()

    transport.connect()

    assert transport.send(b"hello") is True


def test_receive_without_connection():
    transport = UDPTransport()

    assert transport.receive() == b""


def test_receive_with_connection():
    transport = UDPTransport()

    transport.connect()

    assert transport.receive() == b""


def test_reset():
    transport = UDPTransport()

    original_session = transport.session.session_id

    transport.connect()

    transport.reset()

    assert transport.connected is False
    assert transport.session.active is False
    assert transport.session.session_id != original_session


def test_repr_disconnected():
    transport = UDPTransport()

    text = repr(transport)

    assert "UDPTransport" in text
    assert "connected=False" in text
    assert f"port={transport.port}" in text


def test_repr_connected():
    transport = UDPTransport(port=1234)

    transport.connect()

    text = repr(transport)

    assert "UDPTransport" in text
    assert "connected=True" in text
    assert "port=1234" in text
