"""
Tests for Behringer WebSocket transport.
"""

import pytest

from src.official_drivers.behringer.transport.websocket_transport import (
    BehringerWebSocketTransport,
)


def test_default_values():
    """Valida os valores padrão."""

    transport = BehringerWebSocketTransport()

    assert transport.host == ""
    assert transport.port == 10023
    assert transport.connected is False
    assert transport.timeout == 5.0


def test_connect():
    """Valida a conexão."""

    transport = BehringerWebSocketTransport()

    transport.connect()

    assert transport.connected is True
    assert transport.is_connected is True


def test_disconnect():
    """Valida a desconexão."""

    transport = BehringerWebSocketTransport()

    transport.connect()
    transport.disconnect()

    assert transport.connected is False
    assert transport.is_connected is False


def test_send_connected():
    """Valida envio de dados conectado."""

    transport = BehringerWebSocketTransport()

    transport.connect()

    data = b"hello"

    assert transport.send(data) == len(data)


def test_send_disconnected():
    """Não deve enviar quando desconectado."""

    transport = BehringerWebSocketTransport()

    with pytest.raises(
        RuntimeError,
        match="WebSocket transport is not connected.",
    ):
        transport.send(b"hello")


def test_receive_connected():
    """Valida recebimento conectado."""

    transport = BehringerWebSocketTransport()

    transport.connect()

    assert transport.receive() == b""


def test_receive_disconnected():
    """Não deve receber quando desconectado."""

    transport = BehringerWebSocketTransport()

    with pytest.raises(
        RuntimeError,
        match="WebSocket transport is not connected.",
    ):
        transport.receive()


def test_is_connected_property():
    """Valida a propriedade is_connected."""

    transport = BehringerWebSocketTransport()

    assert transport.is_connected is False

    transport.connect()

    assert transport.is_connected is True
