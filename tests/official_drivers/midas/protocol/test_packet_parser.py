"""
Tests for MidasPacketParser.
"""

from src.official_drivers.midas.protocol.packet_parser import (
    MidasPacketParser,
)


def test_parse_packet() -> None:
    """
    Deve interpretar um pacote contendo endereço e argumentos.
    """

    parser = MidasPacketParser()

    address, arguments = parser.parse(
        b"/ch/01/mix/fader 0.75 on",
    )

    assert address == "/ch/01/mix/fader"
    assert arguments == ("0.75", "on")


def test_parse_empty_packet() -> None:
    """
    Deve retornar valores vazios para um pacote vazio.
    """

    parser = MidasPacketParser()

    address, arguments = parser.parse(b"")

    assert address == ""
    assert arguments == ()


def test_decode() -> None:
    """
    Deve decodificar um pacote.
    """

    parser = MidasPacketParser()

    assert parser.decode(
        b"/config/name Main",
    ) == "/config/name Main"


def test_packet_size() -> None:
    """
    Deve retornar o tamanho do pacote.
    """

    parser = MidasPacketParser()

    packet = b"/test"

    assert parser.packet_size(packet) == len(packet)


def test_is_empty() -> None:
    """
    Deve identificar quando um pacote está vazio.
    """

    parser = MidasPacketParser()

    assert parser.is_empty(b"") is True
    assert parser.is_empty(b"/test") is False


def test_repr() -> None:
    """
    Deve gerar uma representação textual.
    """

    parser = MidasPacketParser()

    representation = repr(parser)

    assert "MidasPacketParser" in representation
    assert "utf-8" in representation
