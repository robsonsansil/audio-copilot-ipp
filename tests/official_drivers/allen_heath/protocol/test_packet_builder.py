"""
Audio Copilot

Official Driver
Allen & Heath

Tests for Packet Builder.
"""

from src.official_drivers.allen_heath.protocol.packet_builder import (
    PacketBuilder,
)


def test_instance() -> None:
    """
    Deve instanciar o PacketBuilder.
    """

    packet_builder = PacketBuilder()

    assert isinstance(
        packet_builder,
        PacketBuilder,
    )


def test_build_returns_bytes() -> None:
    """
    Deve retornar um objeto bytes.
    """

    packet_builder = PacketBuilder()

    packet = packet_builder.build()

    assert isinstance(
        packet,
        bytes,
    )


def test_build_returns_empty_packet() -> None:
    """
    Deve retornar um pacote vazio.
    """

    packet_builder = PacketBuilder()

    packet = packet_builder.build()

    assert packet == b""


def test_call_uses_build() -> None:
    """
    Deve permitir utilizar a instância
    como função.
    """

    packet_builder = PacketBuilder()

    assert packet_builder() == b""


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """

    packet_builder = PacketBuilder()

    representation = repr(
        packet_builder,
    )

    assert "PacketBuilder" in representation
