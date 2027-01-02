"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Tests for Packet Parser.
"""

from src.official_drivers.allen_heath.protocol.packet_parser import (
    PacketParser,
)


def test_packet_parser_instance() -> None:
    """
    Deve instanciar o parser.
    """

    parser = PacketParser()

    assert isinstance(
        parser,
        PacketParser,
    )


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """

    parser = PacketParser()

    representation = repr(parser)

    assert "PacketParser" in representation
