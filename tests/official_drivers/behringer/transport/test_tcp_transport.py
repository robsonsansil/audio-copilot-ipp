"""
Tests for Behringer TCP transport.
"""

import pytest

from src.official_drivers.behringer.transport.tcp_transport import (
    BehringerTCPTransport,
)


def test_default_values():
    """Valida os valores padrão."""

    transport = BehringerTCPTransport()

    assert transport.host == ""
    assert transport.port == 10023
    assert transport.connected is False
    assert transport.timeout == 5.0
    assert transport.is_connected is False


def test_connect():
    """Valida a conexão TCP."""

    transport = BehringerTCPTransport()

    transport.connect()

    assert transport.connected is True
    assert transport.is_connected is True


def test_disconnect():
    """Valida a desconexão TCP."""

    transport = BehringerTCPTransport()

    transport.connect()
    transport.disconnect()

    assert transport.connected is False
    assert transport.is_connected is False


def test_send_when_connected():
    """Valida o envio de dados."""

    transport = BehringerTCPTransport()

    transport.connect()

    data = b"hello"

    assert transport.send(data) == len(data)


def test_send_without_connection():
    """Não deve permitir envio desconectado."""

    transport = BehringerTCPTransport()

    with pytest.raises(RuntimeError):
        transport.send(b"hello")


def test_receive_when_connected():
    """Valida o recebimento de dados."""

    transport = BehringerTCPTransport()

    transport.connect()

    assert transport.receive() == b""


def test_receive_without_connection():
    """Não deve permitir recebimento desconectado."""

    transport = BehringerTCPTransport()

    with pytest.raises(RuntimeError):
        transport.receive()


def test_is_connected_property():
    """Valida a propriedade is_connected."""

    transport = BehringerTCPTransport()

    assert transport.is_connected is False

    transport.connect()

    assert transport.is_connected is True
