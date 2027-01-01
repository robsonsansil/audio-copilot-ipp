"""
Tests for Behringer UDP transport.
"""

import pytest

from src.official_drivers.behringer.transport.udp_transport import (
    BehringerUDPTransport,
)


def test_default_values():
    """Valida os valores padrão."""

    transport = BehringerUDPTransport()

    assert transport.host == ""
    assert transport.port == 10023
    assert transport.connected is False
    assert transport.timeout == 5.0


def test_connect():
    """Valida a conexão."""

    transport = BehringerUDPTransport()

    transport.connect()

    assert transport.connected is True
    assert transport.is_connected is True


def test_disconnect():
    """Valida a desconexão."""

    transport = BehringerUDPTransport()

    transport.connect()
    transport.disconnect()

    assert transport.connected is False
    assert transport.is_connected is False


def test_send_connected():
    """Valida envio de dados conectado."""

    transport = BehringerUDPTransport()

    transport.connect()

    data = b"hello"

    assert transport.send(data) == len(data)


def test_send_disconnected():
    """Não deve enviar quando desconectado."""

    transport = BehringerUDPTransport()

    with pytest.raises(
        RuntimeError,
        match="UDP transport is not connected.",
    ):
        transport.send(b"hello")


def test_receive_connected():
    """Valida recebimento conectado."""

    transport = BehringerUDPTransport()

    transport.connect()

    assert transport.receive() == b""


def test_receive_disconnected():
    """Não deve receber quando desconectado."""

    transport = BehringerUDPTransport()

    with pytest.raises(
        RuntimeError,
        match="UDP transport is not connected.",
    ):
        transport.receive()


def test_is_connected_property():
    """Valida a propriedade is_connected."""

    transport = BehringerUDPTransport()

    assert transport.is_connected is False

    transport.connect()

    assert transport.is_connected is True
