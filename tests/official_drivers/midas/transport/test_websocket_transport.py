"""
Audio Copilot

Official Driver Plugin
Midas

WebSocket transport tests.
"""

from src.official_drivers.midas.models.transport_info import (
    TransportInfo,
)
from src.official_drivers.midas.transport.websocket_transport import (
    MidasWebSocketTransport,
)


def create_transport() -> MidasWebSocketTransport:
    """
    Cria uma instância padrão do transporte WebSocket.
    """

    info = TransportInfo(
        protocol="WebSocket",
        host="192.168.1.100",
        port=10023,
    )

    return MidasWebSocketTransport(
        transport=info,
    )


def test_connect() -> None:
    """
    Deve estabelecer a conexão WebSocket.
    """

    transport = create_transport()

    assert transport.is_connected is False

    transport.connect()

    assert transport.is_connected is True


def test_disconnect() -> None:
    """
    Deve encerrar a conexão WebSocket.
    """

    transport = create_transport()

    transport.connect()

    assert transport.is_connected is True

    transport.disconnect()

    assert transport.is_connected is False


def test_send_when_connected() -> None:
    """
    Deve retornar a quantidade de bytes enviados.
    """

    transport = create_transport()

    transport.connect()

    data = b"hello websocket"

    assert transport.send(data) == len(data)


def test_send_when_disconnected() -> None:
    """
    Não deve enviar dados quando desconectado.
    """

    transport = create_transport()

    assert transport.send(b"hello") == 0


def test_receive_when_connected() -> None:
    """
    Deve retornar bytes vazios nesta implementação.
    """

    transport = create_transport()

    transport.connect()

    assert transport.receive() == b""


def test_receive_when_disconnected() -> None:
    """
    Deve retornar bytes vazios quando desconectado.
    """

    transport = create_transport()

    assert transport.receive() == b""


def test_endpoint_property() -> None:
    """
    Deve retornar o endpoint utilizado pelo transporte.
    """

    transport = create_transport()

    assert transport.endpoint == "192.168.1.100:10023"


def test_repr() -> None:
    """
    Deve gerar uma representação textual válida.
    """

    transport = create_transport()

    expected = (
        "MidasWebSocketTransport("
        "endpoint='192.168.1.100:10023', "
        "connected=False)"
    )

    assert repr(transport) == expected
