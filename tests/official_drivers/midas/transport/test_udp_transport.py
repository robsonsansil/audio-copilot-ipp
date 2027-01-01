"""
Audio Copilot

Official Driver Plugin
Midas

UDP transport tests.
"""

from src.official_drivers.midas.models.transport_info import (
    TransportInfo,
)
from src.official_drivers.midas.transport.udp_transport import (
    MidasUdpTransport,
)


def create_transport() -> MidasUdpTransport:
    """
    Cria uma instância padrão do transporte UDP.
    """

    info = TransportInfo(
        host="192.168.1.100",
        port=10024,
    )

    return MidasUdpTransport(
        transport=info,
    )


def test_connect() -> None:
    """
    Deve inicializar o transporte UDP.
    """

    transport = create_transport()

    assert transport.is_connected is False

    transport.connect()

    assert transport.is_connected is True


def test_disconnect() -> None:
    """
    Deve finalizar o transporte UDP.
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

    data = b"hello"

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
    Deve retornar o endpoint do transporte.
    """

    transport = create_transport()

    assert transport.endpoint == "192.168.1.100:10024"


def test_repr() -> None:
    """
    Deve gerar representação textual válida.
    """

    transport = create_transport()

    expected = (
        "MidasUdpTransport("
        "endpoint='192.168.1.100:10024', "
        "connected=False)"
    )

    assert repr(transport) == expected
