"""
Audio Copilot

Official Driver Plugin
Soundcraft

Tests for Client.
"""

from src.official_drivers.soundcraft.connection.connection_manager import (
    ConnectionManager,
)
from src.official_drivers.soundcraft.transport.client import Client


def test_create_client():
    client = Client()

    assert isinstance(client, Client)


def test_connection_property():
    client = Client()

    assert isinstance(client.connection, ConnectionManager)


def test_initially_disconnected():
    client = Client()

    assert client.is_connected is False


def test_connect():
    client = Client()

    client.connect("192.168.0.100", 80)

    assert client.is_connected is True
    assert client.connection.address == "192.168.0.100"
    assert client.connection.port == 80


def test_disconnect():
    client = Client()

    client.connect("192.168.0.100", 80)
    client.disconnect()

    assert client.is_connected is False
    assert client.connection.address is None
    assert client.connection.port is None


def test_send_without_connection():
    client = Client()

    assert client.send("GET STATUS") is False


def test_send_with_connection():
    client = Client()

    client.connect("192.168.0.100", 80)

    assert client.send("GET STATUS") is True


def test_receive_without_connection():
    client = Client()

    assert client.receive() is None


def test_receive_with_connection():
    client = Client()

    client.connect("192.168.0.100", 80)

    assert client.receive() is None


def test_reset():
    client = Client()

    client.connect("192.168.0.100", 80)

    assert client.is_connected is True

    client.reset()

    assert client.is_connected is False
    assert client.connection.address is None
    assert client.connection.port is None


def test_repr():
    client = Client()

    text = repr(client)

    assert "Client" in text
    assert "connected=False" in text

    client.connect("192.168.0.100", 80)

    text = repr(client)

    assert "connected=True" in text
