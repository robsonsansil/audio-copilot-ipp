"""
Audio Copilot

Official Driver
Soundcraft

Tests for Soundcraft Protocol.
"""

from src.official_drivers.soundcraft.protocol.packet_builder import (
    PacketBuilder,
)
from src.official_drivers.soundcraft.protocol.packet_parser import (
    PacketParser,
)
from src.official_drivers.soundcraft.protocol.soundcraft_protocol import (
    SoundcraftProtocol,
)


def create_protocol() -> SoundcraftProtocol:
    """
    Cria uma instância do protocolo para os testes.
    """
    return SoundcraftProtocol(
        packet_builder=PacketBuilder(),
        packet_parser=PacketParser(),
    )


def test_protocol_instance() -> None:
    """
    Deve criar uma instância do protocolo.
    """
    protocol = create_protocol()

    assert isinstance(protocol, SoundcraftProtocol)


def test_packet_builder_property() -> None:
    """
    Deve expor o PacketBuilder.
    """
    protocol = create_protocol()

    assert isinstance(protocol.packet_builder, PacketBuilder)


def test_packet_parser_property() -> None:
    """
    Deve expor o PacketParser.
    """
    protocol = create_protocol()

    assert isinstance(protocol.packet_parser, PacketParser)


def test_build_packet() -> None:
    """
    Deve construir um pacote.
    """
    protocol = create_protocol()

    assert protocol.build_packet() == b""


def test_parse_packet() -> None:
    """
    Deve interpretar um pacote.
    """
    protocol = create_protocol()

    packet = b"\x01\x02\x03"

    assert protocol.parse_packet(packet) == {
        "packet": packet,
    }


def test_repr_contains_class_name() -> None:
    """
    __repr__ deve conter o nome da classe.
    """
    protocol = create_protocol()

    assert repr(protocol) == "SoundcraftProtocol()"
