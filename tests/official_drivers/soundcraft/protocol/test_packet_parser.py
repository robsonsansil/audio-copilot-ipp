"""
Audio Copilot

Official Driver
Soundcraft

Tests for Packet Parser.
"""

from src.official_drivers.soundcraft.protocol.packet_parser import (
    PacketParser,
)


def test_packet_parser_instance() -> None:
    """
    Deve criar uma instância do PacketParser.
    """
    parser = PacketParser()

    assert isinstance(parser, PacketParser)


def test_parse_returns_dictionary() -> None:
    """
    O método parse() deve retornar um dicionário.
    """
    parser = PacketParser()

    result = parser.parse(b"\x01\x02")

    assert isinstance(result, dict)


def test_parse_returns_original_packet() -> None:
    """
    O pacote recebido deve ser retornado no dicionário.
    """
    parser = PacketParser()

    packet = b"\x10\x20\x30"

    result = parser.parse(packet)

    assert result == {
        "packet": packet,
    }


def test_call_delegates_to_parse() -> None:
    """
    __call__ deve delegar para parse().
    """
    parser = PacketParser()

    packet = b"\xaa\xbb"

    assert parser(packet) == parser.parse(packet)


def test_repr_contains_class_name() -> None:
    """
    __repr__ deve conter o nome da classe.
    """
    parser = PacketParser()

    assert repr(parser) == "PacketParser()"
