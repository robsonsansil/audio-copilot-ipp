"""
Audio Copilot

Official Driver
Allen & Heath

Tests for AllenHeathProtocol.
"""

from src.official_drivers.allen_heath.protocol.allen_heath_protocol import (
    AllenHeathProtocol,
)
from src.official_drivers.allen_heath.protocol.packet_builder import (
    PacketBuilder,
)
from src.official_drivers.allen_heath.protocol.packet_parser import (
    PacketParser,
)


def create_protocol() -> AllenHeathProtocol:
    """
    Cria uma instância do protocolo.
    """
    return AllenHeathProtocol(
        packet_builder=PacketBuilder(),
        packet_parser=PacketParser(),
    )


def test_protocol_instance() -> None:
    """
    Deve criar uma instância do protocolo.
    """
    protocol = create_protocol()

    assert isinstance(
        protocol,
        AllenHeathProtocol,
    )


def test_packet_builder_property() -> None:
    """
    Deve expor o PacketBuilder.
    """
    protocol = create_protocol()

    assert isinstance(
        protocol.packet_builder,
        PacketBuilder,
    )


def test_packet_parser_property() -> None:
    """
    Deve expor o PacketParser.
    """
    protocol = create_protocol()

    assert isinstance(
        protocol.packet_parser,
        PacketParser,
    )


def test_build_packet_returns_bytes() -> None:
    """
    Deve construir um pacote.
    """
    protocol = create_protocol()

    packet = protocol.build_packet()

    assert isinstance(
        packet,
        bytes,
    )


def test_parse_packet_returns_dictionary() -> None:
    """
    Deve interpretar um pacote.
    """
    protocol = create_protocol()

    result = protocol.parse_packet(
        b"\x01\x02",
    )

    assert result == {
        "packet": b"\x01\x02",
    }


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """
    protocol = create_protocol()

    assert (
        repr(protocol)
        == "AllenHeathProtocol()"
    )
