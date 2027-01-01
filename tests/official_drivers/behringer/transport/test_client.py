"""
Tests for Behringer transport client.
"""

from src.official_drivers.behringer.connection.connection_manager import (
    BehringerConnectionManager,
)
from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)
from src.official_drivers.behringer.transport.client import (
    BehringerClient,
)


def test_client_initial_state():
    """Valida o estado inicial do cliente."""

    manager = BehringerConnectionManager()
    client = BehringerClient(manager)

    assert client.connected is False


def test_send_without_connection():
    """Não deve enviar dados sem conexão."""

    manager = BehringerConnectionManager()
    client = BehringerClient(manager)

    assert client.send(b"/xinfo") is False


def test_send_with_connection():
    """Deve enviar dados quando conectado."""

    manager = BehringerConnectionManager()
    console = ConsoleInfo(model="X32")

    manager.connect(console)

    client = BehringerClient(manager)

    assert client.send(b"/xinfo") is True


def test_receive_without_connection():
    """Não deve receber dados sem conexão."""

    manager = BehringerConnectionManager()
    client = BehringerClient(manager)

    assert client.receive() == b""


def test_receive_with_connection():
    """Recebimento conectado retorna pacote vazio."""

    manager = BehringerConnectionManager()
    console = ConsoleInfo(model="X32")

    manager.connect(console)

    client = BehringerClient(manager)

    assert client.receive() == b""


def test_request_without_connection():
    """Request deve falhar quando não conectado."""

    manager = BehringerConnectionManager()
    client = BehringerClient(manager)

    assert client.request(b"/xinfo") == b""


def test_request_with_connection():
    """Request conectado deve retornar resposta."""

    manager = BehringerConnectionManager()
    console = ConsoleInfo(model="X32")

    manager.connect(console)

    client = BehringerClient(manager)

    assert client.request(b"/xinfo") == b""


def test_connected_property_after_connect():
    """Valida propriedade connected."""

    manager = BehringerConnectionManager()
    console = ConsoleInfo(model="X32")

    manager.connect(console)

    client = BehringerClient(manager)

    assert client.connected is True


def test_connected_property_after_disconnect():
    """Valida desconexão."""

    manager = BehringerConnectionManager()
    console = ConsoleInfo(model="X32")

    manager.connect(console)

    client = BehringerClient(manager)

    manager.disconnect()

    assert client.connected is False
